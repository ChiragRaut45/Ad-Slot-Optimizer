# 🎬 Job Sequencing Algorithm Visualizer

3 algorithms for ad slot optimization with interactive dashboard.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Dashboard
```bash
python interactive_dashboard.py
```
Opens at: **http://localhost:5000**

### 3. Optional: Seed Database
```bash
python seed_database.py
```

---

## 📊 The 3 Algorithms

| Algorithm | Strategy | Best For |
|-----------|----------|----------|
| **Algorithm 1: Greedy** 💰 | Sort by Bid (highest) | Maximize Revenue |
| **Algorithm 2: EDF** 📅 | Sort by Deadline | Meet Deadlines |
| **Algorithm 3: Weighted** ⚖️ | Bid × Relevance | Balance Profit & Quality |

---

## 📁 Project Structure

```
ad-slot-optimizer/
├── interactive_dashboard.py       # Flask server
├── job_sequencing_algorithms.py   # Core algorithms
├── config.py                      # Settings
├── seed_database.py               # Database initialization
├── requirements.txt               # Dependencies
└── templates/
    └── interactive_dashboard.html # Dashboard UI
```

---

## 🎮 Dashboard Features

- **Run Individual Algorithms**: Click any button to see step-by-step execution
- **Run All 3**: Compare all algorithms side-by-side
- **Visualize Slots**: See 10 time slots with filled/empty status
- **Live Metrics**: Revenue, quality, fill rate, scheduled count
- **Beautiful UI**: Dark theme with cyan/purple/pink colors
All ads scheduled successfully!
```

---

### **Algorithm 3: Weighted Job Scheduling ⚖️**
- **Goal**: Maximize quality-adjusted profit
- **Approach**: Calculate weight = BID × RELEVANCE, sort by weight, prefer high-visibility slots
- **Time Complexity**: O(n²)
- **Best For**: Premium ad placements, branded campaigns
- **Example**: High-value brand ads needing quality + visibility

```
Weight = Bid × Relevance:
  Gaming Console X: $200 × 0.95 = 190.00 → Slot 0 (best visibility)
  Premium Watch: $180 × 0.85 = 153.00 → Slot 1
  Tech Gadgets Pro: $150 × 0.9 = 135.00 → Slot 2
Quality-adjusted profit: $750
```

---

## 📊 Quick Comparison

| Metric | Algorithm 1 | Algorithm 2 | Algorithm 3 |
|--------|------------|------------|------------|
| **Strategy** | High profit first | Early deadline first | Quality + profit |
| **Total Revenue** | $840 | $840 | $750 |
| **Avg Relevance** | 0.80 | 0.80 | 0.84 |
| **Ads Scheduled** | 6/6 | 6/6 | 5/6 |
| **Best For** | Revenue | Deadlines | Balanced |

---

## 🚀 Getting Started

### **Requirements**
```bash
pip install Flask==2.3.3
```

### **Run Console Demo**
```bash
python job_sequencing_algorithms.py
```

Output:
```
============================================================
🎯 Greedy Job Sequencing with Deadlines
============================================================
Description: Maximize profit by scheduling highest-bid ads first

Execution Log:
  📊 Sorted by PROFIT (bid): Gaming Console X($200), Premium Watch($180), ...
  Step 1: ✅ Gaming Console X - Profit $200 → Assigned to Slot 4 (deadline: 4)
  Step 2: ✅ Premium Watch - Profit $180 → Assigned to Slot 6 (deadline: 6)
  ...

Metrics: {'total_revenue': 840, 'avg_relevance': 0.8, 'fill_rate': 60.0, ...}
```

---

## 🎨 Interactive Dashboard

### **Start the Web App**
```bash
python dashboard.py
```

Then open: **`http://localhost:5000`**

### **Dashboard Features**
✅ **3-Panel Layout**: One panel per algorithm  
✅ **Step-by-Step Execution**: Shows how each ad was selected  
✅ **Slot Visualization**: Color-coded slot assignments (0-9)  
✅ **Live Metrics**: Revenue, relevance, fill rate, etc.  
✅ **Comparison Table**: Side-by-side algorithm performance  
✅ **Professional Design**: Gradient themes, responsive layout  

### **Dashboard Sections**

1. **Available Ads Info**
   - All 6 test ads with bid, relevance, deadline, category
   - Easy reference for understanding the data

2. **Algorithm Panels** (3 columns)
   - Execution log with step-by-step selection
   - Slot timeline visualization
   - Performance metrics
   - Color-coded success/failure

3. **Comparison Table**
   - Algorithm names and approaches
   - Side-by-side metrics
   - Easy comparison of results

---

## 📁 Project Structure

```
ad-slot-optimizer/
├── job_sequencing_algorithms.py    # Core algorithms
├── dashboard.py                     # Flask web app
├── templates/
│   └── dashboard.html               # Web UI
├── config.py                        # Configuration
├── ALGORITHM_EXPLANATION.md         # Detailed algorithm guide
├── README.md                        # This file
└── requirements.txt                 # Python dependencies
```

---

## 📚 Key Concepts

### **Greedy Approach**
All 3 algorithms use **greedy strategy**: At each step, make locally optimal choice.

### **Job Sequencing Problem**
- Each job (ad) has: profit (bid), deadline, quality (relevance)
- Limited resources (10 time slots)
- Maximize objective based on algorithm choice

### **Why These Algorithms Matter**
1. **Polynomial Time** - O(n²) suitable for real-world systems
2. **Proven Correctness** - Each optimal for its objective
3. **Practical Applications** - Used in real ad networks, scheduling systems
4. **Educational Value** - Teach core DAA concepts

---

## 🎓 Detailed Explanation

For **complete algorithm analysis** including:
- Mathematical proofs
- Complexity analysis
- When to use each algorithm
- Real-world applications

👉 See **`ALGORITHM_EXPLANATION.md`**

---

## 💡 Key Insights

### **Algorithm 1 (Greedy)** 
```
Pro: Maximizes revenue
Con: May miss some deadlines
Use: Ad networks focused on CPM/CPC
```

### **Algorithm 2 (EDF)**
```
Pro: Never misses deadlines
Con: Lower revenue than greedy
Use: Real-time systems, scheduling-critical apps
```

### **Algorithm 3 (Weighted)**
```
Pro: Balances revenue, quality, and visibility
Con: More complex implementation
Use: Premium platforms, branded ads
```

---

## 🔬 Testing & Validation

### **Sample Data** (6 ads, 10 time slots)
```python
SAMPLE_ADS = [
    {'id': 1, 'name': 'Tech Gadgets Pro', 'bid': 150, 'relevance': 0.9, 'deadline': 5},
    {'id': 2, 'name': 'Fashion Week Sale', 'bid': 120, 'relevance': 0.7, 'deadline': 3},
    {'id': 3, 'name': 'Health Supplements', 'bid': 100, 'relevance': 0.8, 'deadline': 7},
    {'id': 4, 'name': 'Gaming Console X', 'bid': 200, 'relevance': 0.95, 'deadline': 4},
    {'id': 5, 'name': 'Premium Watch', 'bid': 180, 'relevance': 0.85, 'deadline': 6},
    {'id': 6, 'name': 'Fitness App', 'bid': 90, 'relevance': 0.6, 'deadline': 2},
]
```

### **Test Results**
All three algorithms successfully schedule ads:
- Algorithm 1: 6/6 ads scheduled, $840 revenue
- Algorithm 2: 6/6 ads scheduled, $840 revenue
- Algorithm 3: 5/6 ads scheduled, $750 revenue

---

## 🎯 How to Use for Teacher Presentation

### **Step 1: Show Console Output**
```bash
python job_sequencing_algorithms.py
```
Shows detailed step-by-step execution

### **Step 2: Open Dashboard**
```bash
python dashboard.py
```
Visual representation for students

### **Step 3: Highlight Key Differences**
Use the comparison table to show trade-offs between algorithms

### **Step 4: Discuss Trade-offs**
- Revenue vs. Deadlines
- Complexity vs. Optimality
- Practical considerations

---

## 📖 Learning Outcomes

After studying this project, students will understand:

✅ Greedy algorithm design and correctness  
✅ Job scheduling problem variants  
✅ Multi-objective optimization  
✅ Time complexity analysis  
✅ Trade-offs between algorithms  
✅ Real-world algorithm applications  
✅ How to implement and visualize algorithms  

---

## 🔧 Customization

### **Add New Ads**
Edit `SAMPLE_ADS` in `job_sequencing_algorithms.py`:
```python
SAMPLE_ADS = [
    {'id': 7, 'name': 'Your Ad', 'bid': 250, 'relevance': 0.9, 'deadline': 5, 'category': 'Tech'},
    # ... more ads
]
```

### **Change Slot Count**
Modify `num_slots` parameter:
```python
results = run_all_algorithms(SAMPLE_ADS, num_slots=15)
```

### **Customize Slot Weights**
Edit `slot_weights` in the algorithm class for different visibility models.

---

## 📚 References

- **Cormen et al.**: "Introduction to Algorithms" - Chapter 16 (Greedy Algorithms)
- **Liu & Layland**: "Scheduling Algorithms for Multiprogramming in Hard Real-Time Environments"
- **Scheduling Theory**: Classic results in Operations Research

---

## 🎓 Course Information

- **Subject**: Design & Analysis of Algorithms (DAA)
- **Level**: Undergraduate
- **Difficulty**: Intermediate
- **Duration**: 2-3 weeks of study
- **Prerequisites**: Basic algorithms, complexity analysis

---

## 📞 Questions?

This project demonstrates:
1. How classical algorithms work
2. Trade-offs in algorithm design
3. Practical applications of theory
4. How to implement and visualize algorithms

For detailed algorithm analysis, see **ALGORITHM_EXPLANATION.md**

---

**Happy Learning! 🚀**

Built with ❤️ for DAA students  
Designed for classroom presentation and understanding
