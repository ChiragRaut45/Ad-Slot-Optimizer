"""
Ad Slot Optimizer - Interactive Dashboard v2.0 (Final Clean Version)
All errors fixed, production-ready
"""
import os
import logging
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from flask_pymongo import PyMongo
from bson import ObjectId
from dotenv import load_dotenv
from config import DevelopmentConfig
from job_sequencing_algorithms import (
    Algorithm1_GreedyJobSequencing,
    Algorithm2_EarliestDeadlineFirst,
    Algorithm3_WeightedJobScheduling,
)
from seed_database import SAMPLE_ADS

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    CORS(app)
    mongo = PyMongo(app)
    
    def remove_objectid(obj):
        if isinstance(obj, dict):
            return {k: remove_objectid(v) for k, v in obj.items() if not isinstance(v, ObjectId)}
        elif isinstance(obj, list):
            return [remove_objectid(item) for item in obj]
        elif isinstance(obj, ObjectId):
            return str(obj)
        return obj

    def normalize_ad(raw_ad, fallback_id):
        """Normalize ad shape from DB/client into algorithm-compatible schema."""
        if not isinstance(raw_ad, dict):
            return None

        def first_present(*keys, default=None):
            for key in keys:
                if key in raw_ad and raw_ad[key] not in (None, ''):
                    return raw_ad[key]
            return default

        try:
            ad_id = int(first_present('id', 'ad_id', default=fallback_id))
        except (TypeError, ValueError):
            ad_id = fallback_id

        name = str(first_present('name', 'title', 'ad_name', default=f'Ad {ad_id}'))

        try:
            bid = float(first_present('bid', 'price', 'amount', default=0))
        except (TypeError, ValueError):
            bid = 0.0

        try:
            relevance = float(first_present('relevance', 'quality', 'quality_score', default=0.5))
        except (TypeError, ValueError):
            relevance = 0.5

        try:
            deadline = int(first_present('deadline', 'slot', 'due_slot', default=0))
        except (TypeError, ValueError):
            deadline = 0

        category = str(first_present('category', 'type', default='General'))

        # Keep algorithm constraints sane.
        relevance = max(0.0, min(relevance, 1.0))
        deadline = max(0, deadline)

        return {
            'id': ad_id,
            'name': name,
            'bid': bid,
            'relevance': relevance,
            'deadline': deadline,
            'category': category
        }

    def normalize_ads(raw_ads):
        normalized = []
        for index, ad in enumerate(raw_ads or [], 1):
            item = normalize_ad(ad, fallback_id=index)
            if item:
                normalized.append(item)
        return normalized

    def next_ad_id():
        """Generate the next numeric ad id from MongoDB or sample data."""
        try:
            existing_ids = []
            for doc in mongo.db.ads.find({}, {'_id': 0, 'id': 1}):
                value = doc.get('id')
                if isinstance(value, int):
                    existing_ids.append(value)
            return (max(existing_ids) + 1) if existing_ids else len(SAMPLE_ADS) + 1
        except Exception:
            return len(SAMPLE_ADS) + 1
    
    @app.route('/')
    def index():
        return render_template('interactive_dashboard.html')

    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy', 'mongodb_available': mongo.db is not None})

    @app.route('/api/ads')
    def get_ads():
        try:
            cursor = mongo.db.ads.find({}, {'_id': 0})
            ads = list(cursor)
            if not ads:
                ads = SAMPLE_ADS.copy()
                logger.info('Using SAMPLE_ADS (DB empty)')
            else:
                ads = remove_objectid(ads)
                logger.info(f'Loaded {len(ads)} ads from MongoDB')
        except Exception as e:
            logger.warning(f'MongoDB error: {e}')
            ads = SAMPLE_ADS.copy()

        return jsonify(normalize_ads(ads))

    @app.route('/api/add-ad', methods=['POST'])
    def add_ad():
        try:
            data = request.get_json() or {}
            cleaned_ad = normalize_ad(data, fallback_id=next_ad_id())

            if not cleaned_ad:
                return jsonify({'status': 'error', 'message': 'Invalid ad payload'}), 400

            result = mongo.db.ads.insert_one(cleaned_ad)
            logger.info(f'Added ad ID: {result.inserted_id}')
            return jsonify({'status': 'success', 'id': str(result.inserted_id)})
        except Exception as e:
            logger.error(f'Add ad failed: {e}')
            message = str(e)
            if 'ObjectId' in message:
                message = 'MongoDB stored an invalid object shape. Re-seed the database and try again.'
            elif 'connection' in message.lower() or 'server selection' in message.lower():
                message = 'MongoDB is not reachable. Check MONGO_URI or start MongoDB.'
            return jsonify({'status': 'error', 'message': message}), 500

    @app.route('/api/delete-ad', methods=['POST'])
    def delete_ad():
        try:
            data = request.get_json() or {}
            ad_id = data.get('id')
            ad_name = data.get('name')

            if ad_id is None and not ad_name:
                return jsonify({'status': 'error', 'message': 'id or name is required'}), 400

            result = None

            if ad_id is not None:
                try:
                    ad_id = int(ad_id)
                except (TypeError, ValueError):
                    pass

                result = mongo.db.ads.delete_one({'id': ad_id})

            if (result is None or result.deleted_count == 0) and ad_name:
                result = mongo.db.ads.delete_one({'name': ad_name})

            if (result is None or result.deleted_count == 0) and isinstance(ad_id, str):
                try:
                    result = mongo.db.ads.delete_one({'_id': ObjectId(ad_id)})
                except Exception:
                    result = result or None

            if result.deleted_count == 0:
                return jsonify({'status': 'error', 'message': 'Ad not found'}), 404

            logger.info(f'Deleted ad ID: {ad_id}')
            return jsonify({'status': 'success', 'deleted_id': ad_id})
        except Exception as e:
            logger.error(f'Delete ad failed: {e}')
            return jsonify({'status': 'error', 'message': str(e)}), 500

    @app.route('/api/run-algorithm', methods=['POST'])
    def run_algorithm():
        try:
            data = request.get_json() or {}
            algorithm_id = data.get('algorithm_id', 1)
            ads_data = normalize_ads(data.get('ads', SAMPLE_ADS))
            num_slots = data.get('num_slots', getattr(app.config, 'NUM_SLOTS', 10))
            
            engines = [
                Algorithm1_GreedyJobSequencing,
                Algorithm2_EarliestDeadlineFirst,
                Algorithm3_WeightedJobScheduling
            ]
            
            if algorithm_id not in range(1, 4):
                return jsonify({'status': 'error', 'message': 'algorithm_id must be 1-3'}), 400

            if not ads_data:
                return jsonify({'status': 'error', 'message': 'No valid ads available to schedule'}), 400
                
            engine = engines[algorithm_id - 1](ads_data, num_slots)
            result = engine.schedule()
            
            response = {
                'status': 'success',
                'algorithm': result['algorithm'],
                'description': result['description'],
                'execution_log': result['execution_log'],
                'slots': [{'ad': ad['id'] if ad else None, 'name': ad['name'] if ad else 'Empty'} for ad in result['slots']],
                'metrics': result['metrics'],
                'scheduled_ads': result['scheduled_ads']
            }
            
            logger.info(f'Algorithm {algorithm_id}: {result["metrics"]["ads_scheduled"]}/{len(ads_data)}')
            return jsonify(response)
        except Exception as e:
            logger.error(f'Run algorithm error: {e}')
            return jsonify({'status': 'error', 'message': str(e)}), 500

    @app.route('/api/run-all-algorithms', methods=['POST'])
    def run_all_algorithms():
        try:
            data = request.get_json() or {}
            ads_data = normalize_ads(data.get('ads', SAMPLE_ADS))
            num_slots = data.get('num_slots', getattr(app.config, 'NUM_SLOTS', 10))
            
            engines = [
                Algorithm1_GreedyJobSequencing,
                Algorithm2_EarliestDeadlineFirst,
                Algorithm3_WeightedJobScheduling
            ]

            if not ads_data:
                return jsonify({'status': 'error', 'message': 'No valid ads available to schedule'}), 400
            
            results = []
            for i, EngineClass in enumerate(engines, 1):
                engine = EngineClass(ads_data, num_slots)
                result = engine.schedule()
                results.append({
                    'algorithm_id': i,
                    'algorithm': result['algorithm'],
                    'description': result['description'],
                    'execution_log': result['execution_log'],
                    'slots': [{'ad': ad['id'] if ad else None, 'name': ad['name'] if ad else 'Empty'} for ad in result['slots']],
                    'metrics': result['metrics']
                })
            
            logger.info('All algorithms executed successfully')
            return jsonify({'status': 'success', 'results': results})
        except Exception as e:
            logger.error(f'Run all error: {e}')
            return jsonify({'status': 'error', 'message': str(e)}), 500

    return app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    logger.info(f'🚀 Dashboard v2.0 CLEAN running at http://127.0.0.1:{port}')
    app.run(host='127.0.0.1', port=port, debug=True)

