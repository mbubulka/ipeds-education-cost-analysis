# 🚀 POWER BI FOUNDATION GUIDE
## IPEDS Higher Education Cost Analysis - Complete Implementation Framework

> **📋 NOTE**: This project has transitioned to **Tableau** for the IPEDS cost analysis.  
> This Power BI guide serves as the **foundation** for future VA GI Bill Decision Aid project.  
> For **Tableau implementation**, see `dashboards/tableau/README.md`

---

## 🎯 **Power BI Foundation Status**
✅ **Complete DAX Measures Library** (60+ measures)  
✅ **Custom Education Theme** (professional styling)  
✅ **Data Model Architecture** (star schema optimized)  
✅ **Step-by-Step Implementation Guide** (ready for future use)

---

### 🎯 **You're Ready to Build!**
✅ **Two-stage pipeline completed**
✅ **All datasets prepared and validated** 
✅ **4 Excel files ready for Power BI import**
✅ **Git repository initialized and committed**

---

## 📊 **STEP 1: Open Power BI Desktop**

1. **Launch Power BI Desktop** (download from powerbi.microsoft.com if needed)
2. **Choose "Get Data"** from the start screen
3. **Select "Excel"** as your data source

---

## 📁 **STEP 2: Import Your Data Files**

### **Import Order (CRITICAL - Follow Exactly):**
```
1️⃣ institution_directory.xlsx    (Dimension table - 6,163 rows)
2️⃣ integrated_cost_data.xlsx     (Main dataset - 3,419 rows)  
3️⃣ cost_scenarios.xlsx           (Scenario analysis - 22,645 rows)
4️⃣ tuition_trends.xlsx           (Time series - 13,593 rows)
```

### **Import Steps for Each File:**
1. **Navigate to**: `D:\Dashboard projects\IPEDS_Analysis\outputs\analysis_ready\`
2. **Select file** (start with institution_directory.xlsx)
3. **Check "Select multiple items"** 
4. **Select all worksheets** 
5. **Click "Load"** (NOT Transform)
6. **Repeat** for each file in order

---

## 🔗 **STEP 3: Configure Data Model**

### **Switch to Model View:**
1. Click **Model view** (table icon on left sidebar)
2. **Arrange tables** in star schema layout:

```
        institution_directory (CENTER)
               ↙    ↓    ↘
   tuition_trends  ←  integrated_cost_data  →  cost_scenarios
```

### **Create Relationships (if not auto-detected):**
- **institution_directory[UNITID]** → **integrated_cost_data[UNITID]**
- **institution_directory[UNITID]** → **cost_scenarios[UNITID]**  
- **institution_directory[UNITID]** → **tuition_trends[UNITID]**

### **Relationship Settings:**
- **Cardinality**: One to Many (1:*)
- **Cross Filter Direction**: Both
- **Make Active**: ✅ Checked for all of them

---

## 🎨 **STEP 4: Apply Custom Theme**

1. **View Tab** → **Themes** → **Browse for themes**
2. **Navigate to**: `dashboards\powerbi\themes\`
3. **Select**: `education_theme.json`
4. **Click** "Open"

**Your Power BI should now have the professional higher education color palette!**

---

## 📏 **STEP 5: Add DAX Measures**

### **Create Essential Measures:**
1. **Right-click** `cost_scenarios` table in Fields panel
2. **Select** "New measure"
3. **Copy and paste** these essential measures:

```dax
// Essential KPIs
Total Institutions = DISTINCTCOUNT(cost_scenarios[UNITID])

Average Total Cost = AVERAGE(cost_scenarios[Total_Cost])

OutOfStatePremium = 
VAR OutOfStateCost = 
    CALCULATE(
        AVERAGE(cost_scenarios[Total_Cost]),
        cost_scenarios[Residency_Status] = "Out-of-State"
    )
VAR InStateCost = 
    CALCULATE(
        AVERAGE(cost_scenarios[Total_Cost]),
        cost_scenarios[Residency_Status] = "In-State"
    )
RETURN 
    OutOfStateCost - InStateCost

TuitionGrowthRate = 
VAR Current2023 = 
    CALCULATE(
        AVERAGE(tuition_trends[Tuition_and_Fees]), 
        tuition_trends[Year_Numeric] = 2023
    )
VAR Previous2022 = 
    CALCULATE(
        AVERAGE(tuition_trends[Tuition_and_Fees]), 
        tuition_trends[Year_Numeric] = 2022
    )
RETURN 
    DIVIDE(Current2023 - Previous2022, Previous2022) * 100
```

**💡 Tip**: Find 60+ more measures in `dashboards\DAX_MEASURES.txt`

### **🔧 SINGLE-LINE VERSIONS - Copy These Exactly:**
**Use these single-line versions to avoid copy-paste formatting issues:**

**Out-of-State Premium (fixed):**
```
OutOfStatePremium = VAR OutOfStateCost = CALCULATE(AVERAGE(cost_scenarios[Total_Cost]), cost_scenarios[Residency_Status] = "Out-of-State") VAR InStateCost = CALCULATE(AVERAGE(cost_scenarios[Total_Cost]), cost_scenarios[Residency_Status] = "In-State") RETURN OutOfStateCost - InStateCost
```

**Tuition Growth Rate:**
```
TuitionGrowthRate = VAR Current2023 = CALCULATE(AVERAGE(tuition_trends[Tuition_and_Fees]), tuition_trends[Year_Numeric] = 2023) VAR Previous2022 = CALCULATE(AVERAGE(tuition_trends[Tuition_and_Fees]), tuition_trends[Year_Numeric] = 2022) RETURN DIVIDE(Current2023 - Previous2022, Previous2022) * 100
```

**🎯 Key Fixes:**
- **Removed all spaces** from measure names
- **Single-line format** prevents copy-paste line break issues
- **Complete syntax** with proper RETURN statements

---

## 📊 **STEP 6: Create Your First Dashboard Page**

### **Page 1: Executive Overview**

#### **Add KPI Cards (Top Row):**
1. **Insert** → **Card** visual
2. **Drag measures** to "Fields":
   - Average Total Cost
   - Total Institutions  
   - Out-of-State Premium
   - Tuition Growth Rate
3. **Format** as currency/percentage as appropriate

#### **Add US Map (Bottom Left):**
1. **Insert** → **Map** visual (filled map)
2. **Location**: `institution_directory[STABBR]`
3. **Values**: `Average Total Cost`
4. **Format** with custom colors

#### **Add Trend Chart (Bottom Right):**
1. **Insert** → **Line chart**
2. **Axis**: `tuition_trends[Academic_Year]`
3. **Values**: `Average Total Cost`
4. **Legend**: `institution_directory[Institution_Type]`

#### **Add Filters (Right Panel):**
1. **Insert** → **Slicer**
2. **Add slicers for**:
   - Region
   - Institution Type
   - State (dropdown)

---

## 🎯 **STEP 7: Test Your Dashboard**

### **Functionality Checklist:**
- [ ] **KPI cards** show reasonable values ($15K-$50K range)
- [ ] **Map** displays state-level data with color coding
- [ ] **Trend chart** shows 4-year progression (2020-2024)
- [ ] **Slicers** filter all visuals when selections change
- [ ] **Cross-filtering** works between visuals

### **Expected Data Ranges:**
- **Total Institutions**: 3,419
- **Average Total Cost**: ~$25K-$35K  
- **Out-of-State Premium**: ~$10K-$15K
- **Tuition Growth Rate**: 2-8% annually

---

## 🔧 **STEP 8: Advanced Features**

### **Add More Pages:**
1. **Cost Comparison Explorer** (use `cost_comparison_page.json` template)
2. **Geographic Analysis** (state-level deep dive)
3. **Trend Analysis** (use `trend_analysis_page.json` template)  
4. **Institution Finder** (searchable directory)

### **Mobile Layout:**
1. **View** → **Mobile layout**
2. **Drag essential visuals** to mobile canvas
3. **Resize for touch interaction**

---

## 📱 **STEP 9: Publishing (Optional)**

### **Power BI Service:**
1. **File** → **Publish** → **Publish to Power BI**
2. **Select workspace** 
3. **Configure refresh** (manual for IPEDS annual updates)
4. **Share dashboard** with stakeholders

---

## 🎉 **Congratulations!**

You now have a **professional Power BI dashboard** analyzing higher education costs across:
- **3,419 institutions**
- **22,645 cost scenarios** 
- **13,593 tuition trend data points**
- **4 years of historical data**

### **What You've Built:**
✅ **Interactive cost comparison** across residency and living situations
✅ **Geographic analysis** with state-level insights  
✅ **Historical trend analysis** with growth calculations
✅ **Professional styling** with custom education theme
✅ **Mobile-responsive** design for all devices

### **Next Steps:**
1. **Explore your data** using the interactive features
2. **Add custom visuals** from AppSource marketplace
3. **Create drill-through pages** for detailed analysis
4. **Set up automatic refresh** for annual IPEDS updates

**Your IPEDS Higher Education Cost Analysis dashboard is ready for professional use!** 🎓📊📈

---

## 📞 **Need Help?**

- **Setup Issues**: Check `dashboards\POWER_BI_SETUP.md`
- **DAX Problems**: Reference `dashboards\DAX_MEASURES.txt`  
- **Data Questions**: Review `outputs\analysis_ready\data_dictionary.json`
- **Architecture**: See `docs\PIPELINE_ARCHITECTURE.md`