"""
Database Seeder Script
Populates MongoDB with sample ads
"""
from pymongo import MongoClient
import sys

# Sample ads data
SAMPLE_ADS = [
    {
        'id': 1,
        'name': 'FlipKart Big Billion Sale',
        'bid': 45000,
        'relevance': 0.92,
        'deadline': 4,
        'category': 'E-Commerce'
    },
    {
        'id': 2,
        'name': 'Zomato Weekend Fest',
        'bid': 28000,
        'relevance': 0.86,
        'deadline': 2,
        'category': 'Food'
    },
    {
        'id': 3,
        'name': 'Tata EV Drive India',
        'bid': 52000,
        'relevance': 0.95,
        'deadline': 5,
        'category': 'Auto'
    },
    {
        'id': 4,
        'name': 'Nykaa Festive Beauty',
        'bid': 34000,
        'relevance': 0.88,
        'deadline': 3,
        'category': 'Lifestyle'
    },
    {
        'id': 5,
        'name': 'HDFC Smart Loan Offer',
        'bid': 39000,
        'relevance': 0.9,
        'deadline': 6,
        'category': 'Finance'
    },
    {
        'id': 6,
        'name': 'Airtel 5G Family Plan',
        'bid': 31000,
        'relevance': 0.84,
        'deadline': 1,
        'category': 'Telecom'
    },
    {
        'id': 7,
        'name': 'New iPhone Launch Campaign',
        'bid': 100000,
        'relevance': 0.4,
        'deadline': 5,
        'category': 'Electronics'
    },
    {
        'id': 8,
        'name': 'Limited Time Offer on Samsung TVs',
        'bid': 40000,
        'relevance': 0.5,
        'deadline': 1,
        'category': 'Electronics'
    },
        {
        'id': 9,
        'name': 'Udemy Programming Courses',
        'bid': 30000,
        'relevance': 0.9,
        'deadline': 4,
        'category': 'Education'
    },
]

def seed_database():
    """Seed MongoDB with sample ads"""
    try:
        # Connect to MongoDB
        client = MongoClient('mongodb://localhost:27017/')
        db = client['ad_scheduler']
        ads_collection = db['ads']
        
        # Clear existing ads
        ads_collection.delete_many({})
        print("✓ Cleared existing ads")
        
        # Insert sample ads
        result = ads_collection.insert_many(SAMPLE_ADS)
        print(f"✓ Inserted {len(result.inserted_ids)} sample ads")
        
        # Display inserted ads
        print("\n📋 Ads in Database:")
        for ad in ads_collection.find({}, {'_id': 0}):
            print(f"  • {ad['name']} - ${ad['bid']} (Deadline: {ad['deadline']})")
        
        client.close()
        print("\n✅ Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error connecting to MongoDB: {e}")
        print("💡 Make sure MongoDB is running: mongod")
        sys.exit(1)

if __name__ == '__main__':
    seed_database()
