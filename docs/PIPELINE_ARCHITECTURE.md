# IPEDS Data Pipeline Architecture Documentation
## Proper Two-Stage Data Processing System

### 🎯 **Pipeline Overview**

This document explains the **proper two-stage data pipeline** implementation that follows data engineering best practices for the IPEDS higher education cost analysis project.

---

## 📊 **Pipeline Architecture**

### **Two-Stage Design**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Raw Data      │    │  Processed Data │    │ Analysis Ready  │
│  data/raw/      │───▶│ data/processed/ │───▶│outputs/analysis │
│                 │    │                 │    │     _ready/     │
│ • Original CSVs │    │ • Cleaned CSVs  │    │ • Dashboard     │
│ • Never modified│    │ • Standardized  │    │   optimized     │
│ • Source truth  │    │ • Validated     │    │ • Power BI      │
│                 │    │ • Derived vars  │    │   ready         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
     Stage 0                 Stage 1                Stage 2
   (Download)           (Data Cleaning)     (Dashboard Prep)
```

### **Why This Architecture?**

1. **Reproducibility** - Each stage can be re-run independently
2. **Traceability** - Clear audit trail of data transformations  
3. **Debugging** - Can isolate issues to specific pipeline stages
4. **Reusability** - Processed data can feed multiple output formats
5. **Data Governance** - Proper separation of concerns

---

## 🔧 **Stage 1: Data Cleaning & Standardization**

### **Purpose**
Transform raw IPEDS data into clean, standardized, validated datasets ready for analysis.

### **Input**
- `data/raw/DRVIC2023/drvic2023.csv` (3,419 institutions)
- `data/raw/HD2023/HD2023.csv` (6,163 institutions)

### **Processing Steps**
1. **Data Loading & Validation**
   - Load CSV files with error handling
   - Validate data types and structure
   - Check for critical missing data

2. **Data Quality Rules**
   ```python
   # UNITID validation
   - Convert to numeric
   - Remove rows with missing UNITID
   
   # Cost data cleaning  
   - Remove negative values (data errors)
   - Remove unrealistic values (<$500 or >$150,000)
   - Convert to proper numeric format
   
   # Text data standardization
   - Trim whitespace
   - Standardize state abbreviations
   - Clean institution names
   ```

3. **Derived Variable Creation**
   ```python
   # Tuition growth rates (2020-2024)
   - Year-over-year growth rates
   - 4-year cumulative growth
   
   # Cost differentials  
   - Out-of-state premiums
   - Living situation cost differences
   ```

4. **Geographic & Categorical Enhancement**
   ```python
   # Census regions mapping
   Northeast, Midwest, South, West
   
   # Institution type classification
   Public 4-year, Private 4-year, Public 2-year, etc.
   ```

### **Output**
- `data/processed/drvic2023_cleaned.csv` - Clean cost data
- `data/processed/hd2023_cleaned.csv` - Clean institutional data  
- `data/processed/stage1_metadata.json` - Processing metadata

### **Quality Assurance**
- Data quality statistics logged
- Before/after row counts tracked
- Missing data patterns documented
- Outlier removal logged

---

## 📊 **Stage 2: Dashboard Preparation & Optimization**

### **Purpose**
Transform cleaned data into analysis-ready formats optimized for Power BI dashboard development.

### **Input**
- Cleaned datasets from `data/processed/`
- Validated and standardized data structure

### **Processing Steps**

1. **Dataset Integration**
   ```python
   # Merge DRVIC and HD data on UNITID
   - Inner join to ensure data consistency
   - Preserve all relevant variables
   - Log merge statistics
   ```

2. **Dashboard-Optimized Dataset Creation**

   **A. Institution Directory** (6,163 institutions)
   ```sql
   -- Dimension table for Power BI relationships
   UNITID, Institution Name, State, Region, 
   Institution Type, Control (Public/Private)
   ```

   **B. Integrated Cost Data** (3,419 institutions)
   ```sql
   -- Main fact table with all cost variables
   All cost scenarios + institutional characteristics + derived variables
   ```

   **C. Cost Scenarios** (22,645 scenarios)
   ```sql
   -- Reshaped for scenario analysis
   UNITID, Residency Status, Living Situation, Total Cost, Academic Year
   8 scenarios per institution: 
   - In-District/In-State/Out-of-State × On-Campus/Off-Campus/With-Family
   ```

   **D. Tuition Trends** (13,593 data points)
   ```sql
   -- Time series analysis ready
   UNITID, Academic Year (2020-21 to 2023-24), Tuition & Fees
   ```

3. **Power BI Optimization**
   ```python
   # Column naming for Power BI
   - Clear, descriptive names
   - No special characters
   - Consistent naming conventions
   
   # Data types optimized
   - Proper numeric formats
   - Date handling
   - Text encoding
   
   # Relationship keys
   - UNITID as primary/foreign key
   - Proper cardinality setup
   ```

### **Output**
- `outputs/analysis_ready/institution_directory.xlsx` - Dimension table
- `outputs/analysis_ready/integrated_cost_data.xlsx` - Main dataset
- `outputs/analysis_ready/cost_scenarios.xlsx` - Scenario analysis
- `outputs/analysis_ready/tuition_trends.xlsx` - Time series data
- `outputs/analysis_ready/data_dictionary.json` - Complete metadata
- `outputs/analysis_ready/pipeline_summary.txt` - Execution report

---

## 🚀 **Pipeline Execution**

### **Command Line Usage**

```bash
# Run complete pipeline (both stages)
python scripts/prepare_data_proper_pipeline.py

# Run only Stage 1 (data cleaning)
python -c "
from scripts.prepare_data_proper_pipeline import IPEDSDataPipeline
pipeline = IPEDSDataPipeline()
pipeline.run_stage1_only()
"

# Run only Stage 2 (dashboard prep)  
python -c "
from scripts.prepare_data_proper_pipeline import IPEDSDataPipeline
pipeline = IPEDSDataPipeline()
pipeline.run_stage2_only()
"
```

### **Pipeline Control Features**

1. **Dependency Checking**
   - Stage 2 automatically checks for Stage 1 completion
   - Validates required processed files exist
   - Prevents execution if dependencies missing

2. **Comprehensive Logging**
   ```
   Pipeline execution logged to:
   - Console output (real-time feedback)
   - pipeline.log (detailed execution log)
   - Stage-specific metadata files
   ```

3. **Error Handling**
   - Graceful failure at any stage
   - Detailed error messages and stack traces
   - Pipeline state tracking

4. **Progress Tracking**
   ```python
   Pipeline State:
   - stage1_completed: True/False
   - stage2_completed: True/False  
   - last_run: timestamp
   - processed_files: list of created files
   - output_files: list of final outputs
   ```

---

## 📋 **Data Flow Verification**

### **Stage 1 Verification Checklist**
- [ ] Raw data loaded successfully
- [ ] Data quality rules applied
- [ ] Row counts match expectations  
- [ ] Derived variables calculated
- [ ] Files saved to `data/processed/`
- [ ] Metadata file created

### **Stage 2 Verification Checklist**  
- [ ] Processed data loaded successfully
- [ ] Dataset integration completed
- [ ] All 4 output datasets created
- [ ] Row counts match expectations:
  - Institution Directory: 6,163 rows
  - Integrated Cost Data: 3,419 rows  
  - Cost Scenarios: 22,645 rows
  - Tuition Trends: 13,593 rows
- [ ] Files saved to `outputs/analysis_ready/`
- [ ] Data dictionary generated
- [ ] Pipeline summary created

---

## 🔍 **Comparison: Old vs New Architecture**

### **Previous Single-Stage Pipeline**
```
data/raw/ ────────────────────────▶ outputs/analysis_ready/
          (direct transformation)
```
**Issues:**
- No intermediate validation
- Hard to debug data issues
- No reusability of cleaned data
- Poor data governance

### **New Two-Stage Pipeline**
```
data/raw/ ──▶ data/processed/ ──▶ outputs/analysis_ready/
     (clean)            (optimize)
```
**Benefits:**
- ✅ Better data governance
- ✅ Easier debugging and validation
- ✅ Reusable cleaned datasets  
- ✅ Clear separation of concerns
- ✅ Industry best practices

---

## 📈 **Performance & Scalability**

### **Execution Times**
- **Stage 1**: ~5-10 seconds (data cleaning)
- **Stage 2**: ~15-20 seconds (dashboard optimization)
- **Total**: ~25-30 seconds for complete pipeline

### **Storage Usage**
```
data/raw/          ~15 MB  (original files)
data/processed/    ~25 MB  (cleaned files, both CSV + Excel)
outputs/analysis_ready/  ~45 MB  (optimized files, both CSV + Excel)
Total:            ~85 MB
```

### **Memory Requirements**
- Peak memory usage: ~200 MB
- Suitable for standard development machines
- Efficient pandas operations

---

## 🛠️ **Maintenance & Updates**

### **Annual IPEDS Updates**
1. Download new IPEDS files to `data/raw/`
2. Run complete pipeline: `python scripts/prepare_data_proper_pipeline.py`
3. Verify data quality with generated reports
4. Update Power BI datasets

### **Pipeline Modifications**
- **Add new data sources**: Extend Stage 1 loading methods
- **New derived variables**: Add to Stage 1 processing
- **New dashboard formats**: Add to Stage 2 optimization
- **Quality rules**: Update Stage 1 validation logic

### **Troubleshooting**
1. Check `pipeline.log` for detailed execution logs
2. Verify input data in `data/raw/` 
3. Check intermediate results in `data/processed/`
4. Validate final outputs in `outputs/analysis_ready/`

This two-stage architecture ensures your IPEDS data pipeline follows industry best practices while maintaining the high-quality Power BI dashboard outputs you need! 🎯📊