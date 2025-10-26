# 🚀 Power BI Desktop Setup Guide
## IPEDS Higher Education Cost Analysis Dashboard

### 📋 **Quick Start Checklist**

**Prerequisites:**
- [ ] Power BI Desktop installed (latest version)
- [ ] IPEDS data preparation completed
- [ ] All Excel files in `outputs/analysis_ready/`

**Setup Steps:**
- [ ] Import data files (Step 1)
- [ ] Configure data model (Step 2)  
- [ ] Add DAX measures (Step 3)
- [ ] Apply custom theme (Step 4)
- [ ] Create dashboard pages (Step 5)

---

## 📊 **Step 1: Data Import**

### **Import Order & Settings**
```powershell
# File import sequence (IMPORTANT: Follow this order)
1️⃣ institution_directory.xlsx → "Load"
2️⃣ integrated_cost_data.xlsx → "Load"  
3️⃣ cost_scenarios.xlsx → "Load"
4️⃣ tuition_trends.xlsx → "Load"
```

### **Power BI Import Steps:**
1. **Open Power BI Desktop**
2. **Home Tab** → **Get Data** → **Excel**
3. **Navigate to**: `d:\Dashboard projects\IPEDS_Analysis\outputs\analysis_ready\`
4. **Select File**: `institution_directory.xlsx`
5. **Select all sheets** → **Load** (not Transform)
6. **Repeat** for remaining files in order

### **Expected Data Structure:**
```
📊 Power BI Fields Panel:
├── 📁 institution_directory (6,163 rows)
│   ├── UNITID (Primary Key)
│   ├── INSTNM (Institution Name)
│   ├── STABBR (State Code)
│   ├── Region
│   ├── Institution_Type
│   └── Control (Public/Private)
├── 📁 integrated_cost_data (3,419 rows)
│   ├── UNITID (Foreign Key)
│   ├── Total_Cost_In_State
│   ├── Total_Cost_Out_State
│   └── Various cost components
├── 📁 cost_scenarios (22,645 rows)
│   ├── UNITID (Foreign Key)
│   ├── Total_Cost
│   ├── Residency_Status
│   └── Living_Situation
└── 📁 tuition_trends (13,593 rows)
    ├── UNITID (Foreign Key)
    ├── Academic_Year
    └── Tuition_and_Fees
```

---

## 🔗 **Step 2: Data Model Configuration**

### **Model View Setup:**
1. **Click Model view** (left sidebar)
2. **Arrange tables** in logical layout:
   ```
   institution_directory (center)
          ↓
   integrated_cost_data ← → cost_scenarios
          ↓
   tuition_trends
   ```

### **Create Relationships:**
```dax
// Auto-detect should find these. If not, create manually:
institution_directory[UNITID] → integrated_cost_data[UNITID]
institution_directory[UNITID] → cost_scenarios[UNITID]  
institution_directory[UNITID] → tuition_trends[UNITID]

// Relationship Settings:
Cardinality: One to Many (1:*)
Cross Filter Direction: Both
Make Active: ✅
Assume Referential Integrity: ✅
```

### **Verify Relationships:**
- **Right-click relationship line** → **Properties**
- **Check settings match above**
- **Test with simple visual** (e.g., Institution count by state)

---

## 📏 **Step 3: Add DAX Measures**

### **Create New Measures:**
1. **Right-click** `cost_scenarios` table
2. **Select** "New measure"
3. **Copy measures** from `DAX_MEASURES.txt`
4. **Start with essential measures:**

```dax
// Essential KPIs (Create these first)
Total Institutions = DISTINCTCOUNT(cost_scenarios[UNITID])

Average Total Cost = AVERAGE(cost_scenarios[Total_Cost])

Out-of-State Premium = 
VAR OutOfStateCost = 
    CALCULATE(AVERAGE(cost_scenarios[Total_Cost]),
              cost_scenarios[Residency_Status] = "Out-of-State")
VAR InStateCost = 
    CALCULATE(AVERAGE(cost_scenarios[Total_Cost]),
              cost_scenarios[Residency_Status] = "In-State")
RETURN OutOfStateCost - InStateCost

Tuition Growth Rate = 
DIVIDE([Current Year Tuition] - [Previous Year Tuition],
       [Previous Year Tuition], 0) * 100
```

### **Measure Organization:**
- **Group measures** by category in fields panel
- **Use folders**: KPIs, Cost Analysis, Trends, Geographic
- **Name consistently**: Use spaces, proper capitalization

---

## 🎨 **Step 4: Apply Custom Theme**

### **Import Theme:**
1. **View tab** → **Themes** → **Browse for themes**
2. **Navigate to**: `dashboards/powerbi/themes/`
3. **Select**: `education_theme.json`
4. **Click** "Open"

### **Verify Theme Application:**
- **Data colors** should match education palette
- **Background** should be clean white
- **Text** should be dark gray for readability

### **Custom Formatting Standards:**
```css
Titles: 16pt, Bold, #212529
Subtitles: 14pt, Regular, #495057
Data Labels: 10pt, Regular, #495057
Axis Labels: 9pt, Regular, #6c757d
Grid Lines: #e9ecef (light gray)
```

---

## 📊 **Step 5: Dashboard Page Creation**

### **Page 1: Executive Overview**
**Purpose**: High-level KPIs and national trends

**Layout Structure:**
```
┌─────────────────────────────────────────────────────────────┐
│  📊 KPI Cards Row (Top)                                     │
│  [Total Institutions] [Avg Cost] [Growth Rate] [Premium]   │
├─────────────────────────────────────────────────────────────┤
│  🗺️ US Map (Left)          │  📈 Trend Chart (Right)      │
│  Average Cost by State      │  4-Year Tuition Growth       │
├─────────────────────────────────────────────────────────────┤
│  📊 Column Chart (Left)     │  🔍 Filter Panel (Right)     │
│  Cost by Institution Type  │  Region, State, Type Slicers │
└─────────────────────────────────────────────────────────────┘
```

**Visual Configuration:**
- **KPI Cards**: Use measures, format as currency
- **Map Visual**: Filled map, color by Average Total Cost
- **Line Chart**: Academic year x-axis, tuition y-axis
- **Column Chart**: Institution type x-axis, cost y-axis
- **Slicers**: Dropdown style, single-select

### **Page 2: Cost Comparison Explorer**
**Purpose**: Detailed cost scenario analysis

**Key Visuals:**
- **Matrix**: Institutions × Cost scenarios
- **Clustered Columns**: Residency comparison
- **Scatter Plot**: Cost vs. enrollment
- **Stacked Bar**: Living situation costs

### **Page 3: Geographic Analysis**
**Purpose**: State and regional deep dive

**Key Visuals:**
- **Shape Map**: Detailed state boundaries
- **Treemap**: States sized by average cost  
- **Regional Line Chart**: Multi-year trends
- **Top/Bottom Table**: Most/least expensive states

### **Page 4: Trend Analysis** 
**Purpose**: Historical patterns and growth

**Key Visuals:**
- **Multi-Line Chart**: Trends by sector
- **Waterfall**: Year-over-year changes
- **Histogram**: Growth rate distribution
- **Area Chart**: Cumulative regional growth

### **Page 5: Institution Finder**
**Purpose**: Search and compare specific schools

**Key Visuals:**
- **Table**: Searchable institution list
- **Comparison Chart**: Selected institutions
- **Individual Trends**: School-specific data
- **Detail Cards**: Selected institution info

---

## 🎯 **Step 6: Interactive Features**

### **Cross-Filtering Setup:**
```
Filter Flow:
Slicers → All Visuals (Bidirectional)
Map → Other Visuals (Selection highlights)
Charts → Related Visuals (Drill-through context)
```

### **Drill-Through Pages:**
1. **Create drill-through** from overview to details
2. **Add drill-through filters** for Institution, State
3. **Include back button** for navigation
4. **Test drill-through** functionality

### **Bookmarks for Navigation:**
- **State Views**: Preset state selections
- **Institution Types**: Quick type filters  
- **Cost Ranges**: High/Medium/Low cost views
- **Time Periods**: Different year ranges

---

## 📱 **Step 7: Mobile Optimization**

### **Create Mobile Layout:**
1. **View tab** → **Mobile layout**
2. **Drag visuals** to mobile canvas
3. **Resize** for touch interaction
4. **Test** on phone simulator

### **Mobile Page Priority:**
- **Overview**: KPIs + Map only
- **Search**: Institution finder optimized
- **Comparison**: Simple cost comparisons

---

## 🔧 **Step 8: Performance Optimization**

### **Data Model Optimization:**
```dax
// Create aggregation tables for better performance
State Summary = 
SUMMARIZECOLUMNS(
    institution_directory[STABBR],
    "Avg Cost", [Average Total Cost],
    "Institution Count", [Total Institutions]
)
```

### **Visual Performance:**
- **Limit visuals** per page (max 8-10)
- **Use topN** filters for large lists  
- **Optimize DAX** with variables
- **Enable query reduction** in options

---

## 🚀 **Step 9: Publishing Setup**

### **Pre-Publish Checklist:**
- [ ] All measures working correctly
- [ ] Visuals formatted consistently
- [ ] Mobile layouts created
- [ ] Performance optimized
- [ ] Data source credentials configured

### **Publish to Power BI Service:**
1. **File** → **Publish** → **Publish to Power BI**
2. **Select workspace** (create if needed)
3. **Configure data refresh** (manual for IPEDS annual updates)
4. **Set up sharing** permissions
5. **Test dashboard** functionality in service

---

## 📞 **Troubleshooting Guide**

### **Common Issues:**

**Data Import Problems:**
- ❗ **Error**: "File not found"
  - ✅ **Solution**: Check file paths, ensure data prep completed
- ❗ **Error**: "Relationship creation failed"  
  - ✅ **Solution**: Verify UNITID columns exist and contain data

**Performance Issues:**
- ❗ **Slow loading visuals**
  - ✅ **Solution**: Reduce data volume, optimize DAX, use aggregations
- ❗ **Memory errors**
  - ✅ **Solution**: Close other applications, use 64-bit Power BI

**Visual Display Problems:**
- ❗ **Blank visuals**
  - ✅ **Solution**: Check measures, verify relationships, add sample data
- ❗ **Incorrect calculations**
  - ✅ **Solution**: Review DAX syntax, test with known values

### **Support Resources:**
- **Power BI Documentation**: docs.microsoft.com/power-bi
- **DAX Reference**: dax.guide  
- **Community**: community.powerbi.com
- **IPEDS Documentation**: nces.ed.gov/ipeds

---

## 📈 **Success Metrics**

### **Dashboard Functionality Tests:**
- [ ] All KPIs calculate correctly
- [ ] Maps display data properly  
- [ ] Filters work across visuals
- [ ] Drill-through navigation functions
- [ ] Mobile layout displays correctly
- [ ] Export functionality works

### **Data Validation:**
- [ ] Total institution count matches source (3,419)
- [ ] Cost ranges are reasonable ($10K - $80K)
- [ ] Growth rates are plausible (-5% to +15%)
- [ ] Geographic distribution is complete

This setup guide ensures a successful Power BI implementation of your IPEDS higher education cost analysis dashboard! 🎓📊