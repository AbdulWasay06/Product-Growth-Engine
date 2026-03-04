# 🚀 Product Growth Engine: The "Aha! Moment" Analysis

## 📊 Project Overview
This project simulates a high-scale **Product Analytics** workflow. The goal was to identify the specific **"Aha! Moment"**—the user behavior most predictive of long-term retention—for a SaaS application. By bridging the gap between raw data engineering and executive-level business strategy, this project demonstrates a full-stack approach to data science.



---

## 🛠️ The Technical Stack & Architecture
* **Language:** Python 3.13
* **Database Engine:** DuckDB (High-performance in-process OLAP)
* **Libraries:** `pandas`, `statsmodels`, `scipy`, `matplotlib`, `seaborn`
* **Data Modeling:** Fact-Dimension Schema (User-Event Relationship)

---

## 🏗️ Detailed Pipeline

### 1. Data Engineering (Synthetic Event Generation)
To simulate real-world scale, I developed a Python-based event generator that produced:
* **2,000 Unique Users** with varying attributes (Plan type, Device).
* **19,000+ Behavioral Events** (Logins, Page Views, Collaborations).
* **Intentional Bias:** I programmed a "hidden" correlation where `is_collaborator` users were given a higher probability of frequent activity to test if analytical tools could correctly "discover" the truth.

### 2. SQL Analytics (The Discovery)
Using **DuckDB**, I performed complex aggregations to calculate the engagement gap.
```sql
SELECT 
    event_type, 
    COUNT(*) as total_count, 
    COUNT(DISTINCT user_id) as unique_users
FROM events 
GROUP BY event_type;

```
**Finding:** Collaborators performed an average of **19.9 actions**, while normal users performed only **5.0**.

### 3. Statistical Validation (The Proof)
I applied a **Logistic Regression** model to determine the probability of a user being "retained" (defined as >15 actions).

* **Coefficient:** 45.91 (Extremely strong positive correlation).
* **Pseudo R-Squared:** 0.66 (High explanatory power).
* **P-Value:** 0.000 (Statistically significant).

### 4. A/B Testing Simulation
I simulated a **Randomized Controlled Trial (RCT)** to evaluate if a new onboarding flow would increase conversion.

* **Control (Group A):** 10.8% conversion.

* **Variant (Group B):** 13.6% conversion.

* **Result:** P-Value of **0.055**. While positive, it did not meet the 0.05 threshold for significance, leading to a recommendation for further testing.