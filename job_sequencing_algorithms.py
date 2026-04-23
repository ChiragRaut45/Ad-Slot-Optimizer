"""
3 Job Sequencing Algorithms for Ad Slot Optimization
Designed for educational demonstration
"""

class JobSequencingEngine:
    """Base class for job sequencing"""
    
    def __init__(self, ads, num_slots=10):
        self.ads = ads
        self.num_slots = num_slots
        self.slot_weights = {i: 1.0 - (i * 0.1) for i in range(num_slots)}  # Slot importance
        self.slots = [None] * num_slots
        self.execution_log = []
    
    def reset(self):
        """Reset algorithm state"""
        self.slots = [None] * self.num_slots
        self.execution_log = []
    
    def calculate_metrics(self, scheduled_ads):
        """Calculate performance metrics"""
        total_revenue = sum(ad['bid'] for ad in scheduled_ads)
        avg_relevance = sum(ad['relevance'] for ad in scheduled_ads) / len(scheduled_ads) if scheduled_ads else 0
        fill_rate = len(scheduled_ads) / self.num_slots * 100
        deadline_misses = sum(1 for ad in self.ads if ad not in scheduled_ads)
        
        return {
            'total_revenue': round(total_revenue, 2),
            'avg_relevance': round(avg_relevance, 2),
            'fill_rate': round(fill_rate, 2),
            'ads_scheduled': len(scheduled_ads),
            'ads_unscheduled': deadline_misses,
            'revenue_per_slot': round(total_revenue / self.num_slots, 2) if self.num_slots > 0 else 0
        }


class Algorithm1_GreedyJobSequencing(JobSequencingEngine):
    """
    Algorithm 1: Greedy Job Sequencing with Deadlines
    
    Approach:
    - Sort jobs by profit (descending)
    - For each job, assign to latest available slot ≤ deadline
    - Maximizes total profit
    
    Time Complexity: O(n²) in worst case
    Space Complexity: O(n)
    """
    
    def schedule(self):
        """Execute scheduling"""
        self.reset()
        scheduled_ads = []
        
        # Sort by bid (profit) in descending order
        sorted_ads = sorted(self.ads, key=lambda x: x['bid'], reverse=True)
        self.execution_log.append(f"📊 Sorted by PROFIT (bid): {', '.join([f'{ad['name']}(${ad['bid']})' for ad in sorted_ads])}")
        
        # Assign each ad to latest available slot ≤ deadline
        for step, ad in enumerate(sorted_ads, 1):
            slot = self._find_latest_available_slot(ad)
            
            if slot is not None:
                self.slots[slot] = ad
                scheduled_ads.append(ad)
                reason = f"Profit ${ad['bid']} → Assigned to Slot {slot} (deadline: {ad['deadline']})"
                self.execution_log.append(f"Step {step}: ✅ {ad['name']} - {reason}")
            else:
                reason = f"No slot available before deadline {ad['deadline']}"
                self.execution_log.append(f"Step {step}: ❌ {ad['name']} - {reason}")
        
        return {
            'algorithm': 'Greedy Job Sequencing with Deadlines',
            'description': 'Maximize profit by scheduling highest-bid ads first',
            'slots': self.slots,
            'scheduled_ads': scheduled_ads,
            'metrics': self.calculate_metrics(scheduled_ads),
            'execution_log': self.execution_log
        }
    
    def _find_latest_available_slot(self, ad):
        """Find latest available slot <= deadline"""
        deadline = min(ad['deadline'], self.num_slots - 1)
        for slot in range(deadline, -1, -1):
            if self.slots[slot] is None:
                return slot
        return None


class Algorithm2_EarliestDeadlineFirst(JobSequencingEngine):
    """
    Algorithm 2: Earliest Deadline First (EDF)
    
    Approach:
    - Sort jobs by deadline (ascending)
    - Assign to earliest available slot
    - Minimizes deadline misses, ensures feasibility
    
    Time Complexity: O(n²)
    Space Complexity: O(n)
    """
    
    def schedule(self):
        """Execute scheduling"""
        self.reset()
        scheduled_ads = []
        
        # Sort by deadline (ascending)
        sorted_ads = sorted(self.ads, key=lambda x: x['deadline'])
        self.execution_log.append(f"📅 Sorted by DEADLINE (earliest first): {', '.join([f'{ad['name']}(D:{ad['deadline']})' for ad in sorted_ads])}")
        
        # Assign each ad to earliest available slot
        for step, ad in enumerate(sorted_ads, 1):
            slot = self._find_earliest_available_slot(ad)
            
            if slot is not None:
                self.slots[slot] = ad
                scheduled_ads.append(ad)
                reason = f"Deadline {ad['deadline']} → Assigned to Slot {slot}"
                self.execution_log.append(f"Step {step}: ✅ {ad['name']} - {reason}")
            else:
                reason = f"No slot available before deadline {ad['deadline']}"
                self.execution_log.append(f"Step {step}: ❌ {ad['name']} - {reason}")
        
        return {
            'algorithm': 'Earliest Deadline First (EDF)',
            'description': 'Minimize deadline misses by prioritizing earliest deadlines',
            'slots': self.slots,
            'scheduled_ads': scheduled_ads,
            'metrics': self.calculate_metrics(scheduled_ads),
            'execution_log': self.execution_log
        }
    
    def _find_earliest_available_slot(self, ad):
        """Find earliest available slot <= deadline"""
        deadline = min(ad['deadline'], self.num_slots - 1)
        for slot in range(deadline + 1):
            if self.slots[slot] is None:
                return slot
        return None


class Algorithm3_WeightedJobScheduling(JobSequencingEngine):
    """
    Algorithm 3: Weighted Job Scheduling
    
    Approach:
    - Weight = bid × relevance (quality-adjusted profit)
    - Sort by weight (descending)
    - Use slot weight preference (higher slot = higher visibility)
    - Maximize weighted profit
    
    Time Complexity: O(n²)
    Space Complexity: O(n)
    """
    
    def schedule(self):
        """Execute scheduling"""
        self.reset()
        scheduled_ads = []
        
        # Calculate weight for each ad
        weighted_ads = []
        for ad in self.ads:
            weight = ad['bid'] * ad['relevance']
            weighted_ads.append((weight, ad))
        
        # Sort by weight (descending)
        weighted_ads.sort(reverse=True, key=lambda x: x[0])
        self.execution_log.append(f"⚖️  Sorted by WEIGHT (Bid × Relevance):")
        for weight, ad in weighted_ads:
            self.execution_log.append(f"   • {ad['name']}: ${ad['bid']} × {ad['relevance']} = {weight:.2f}")
        
        # Assign each ad to best available slot considering weight and deadline
        for step, (weight, ad) in enumerate(weighted_ads, 1):
            slot = self._find_best_slot(ad)
            
            if slot is not None:
                self.slots[slot] = ad
                scheduled_ads.append(ad)
                slot_weight = self.slot_weights.get(slot, 0)
                reason = f"Weight {weight:.2f} → Slot {slot} (visibility: {slot_weight:.1f})"
                self.execution_log.append(f"Step {step}: ✅ {ad['name']} - {reason}")
            else:
                reason = f"No suitable slot available"
                self.execution_log.append(f"Step {step}: ❌ {ad['name']} - {reason}")
        
        return {
            'algorithm': 'Weighted Job Scheduling',
            'description': 'Maximize quality-adjusted profit (bid × relevance) with slot visibility',
            'slots': self.slots,
            'scheduled_ads': scheduled_ads,
            'metrics': self.calculate_metrics(scheduled_ads),
            'execution_log': self.execution_log
        }
    
    def _find_best_slot(self, ad):
        """Find best available slot considering deadline and slot weight"""
        deadline = min(ad['deadline'], self.num_slots - 1)
        
        # Collect available slots with their weights
        candidates = []
        for slot in range(deadline + 1):
            if self.slots[slot] is None:
                slot_weight = self.slot_weights.get(slot, 0)
                candidates.append((slot_weight, slot))
        
        # Choose slot with highest visibility (weight)
        if candidates:
            candidates.sort(reverse=True)
            return candidates[0][1]
        return None


# Sample test data
SAMPLE_ADS = [
    {'id': 1, 'name': 'FlipKart Big Billion Sale', 'bid': 45000, 'relevance': 0.92, 'deadline': 4, 'category': 'E-Commerce'},
    {'id': 2, 'name': 'Zomato Weekend Fest', 'bid': 28000, 'relevance': 0.86, 'deadline': 2, 'category': 'Food'},
    {'id': 3, 'name': 'Tata EV Drive India', 'bid': 52000, 'relevance': 0.95, 'deadline': 5, 'category': 'Auto'},
    {'id': 4, 'name': 'Nykaa Festive Beauty', 'bid': 34000, 'relevance': 0.88, 'deadline': 3, 'category': 'Lifestyle'},
    {'id': 5, 'name': 'HDFC Smart Loan Offer', 'bid': 39000, 'relevance': 0.9, 'deadline': 6, 'category': 'Finance'},
    {'id': 6, 'name': 'Airtel 5G Family Plan', 'bid': 31000, 'relevance': 0.84, 'deadline': 1, 'category': 'Telecom'},
]


def run_all_algorithms(ads=SAMPLE_ADS, num_slots=10):
    """Run all 3 job sequencing algorithms"""
    results = []
    
    engines = [
        Algorithm1_GreedyJobSequencing(ads, num_slots),
        Algorithm2_EarliestDeadlineFirst(ads, num_slots),
        Algorithm3_WeightedJobScheduling(ads, num_slots)
    ]
    
    for engine in engines:
        result = engine.schedule()
        results.append(result)
    
    return results


if __name__ == '__main__':
    # Test the algorithms
    results = run_all_algorithms()
    for result in results:
        print(f"\n{'='*60}")
        print(f"🎯 {result['algorithm']}")
        print(f"{'='*60}")
        print(f"Description: {result['description']}")
        print(f"\nExecution Log:")
        for log in result['execution_log']:
            print(f"  {log}")
        print(f"\nMetrics: {result['metrics']}")
