# 📁 IPEDS Analysis Project - File Structure

**Updated**: October 26, 2025  
**Structure Version**: 2.0 (Dual Platform Organization)

---

## 🗂️ **Complete Project Structure**

```
IPEDS_Analysis/
├── 📄 README.md                           # Main project overview and strategy
├── 📄 PROJECT_STATUS.md                   # Current status and next steps
├── 📄 EXECUTION_GUIDE.md                  # Quick start guide
├── 📄 .gitignore                          # Git ignore patterns
├── 📄 requirements.txt                    # Python dependencies
├── 📄 pipeline.log                        # Pipeline execution log
│
├── 📂 data/                               # Raw and processed datasets
│   ├── 📂 raw/                           # Original IPEDS downloads
│   │   ├── 📄 DRVIC2023.csv             # Cost of attendance data
│   │   ├── 📄 HD2023.csv                # Institutional directory
│   │   └── 📄 SFAV2223.csv              # Military/veteran data
│   └── 📂 processed/                     # Stage 1 cleaned data
│       ├── 📄 cleaned_institutions.csv   # Cleaned institution data
│       ├── 📄 cleaned_costs.csv          # Cleaned cost data
│       └── 📄 data_quality_report.json   # Stage 1 quality report
│
├── 📂 scripts/                           # Data processing scripts
│   ├── 📄 download_data.py               # Automated IPEDS data download
│   ├── 📄 validate_data.py               # Data validation utilities
│   ├── 📄 prepare_data_proper_pipeline.py # Two-stage processing pipeline
│   ├── 📄 prepare_data_csv.py            # Legacy single-stage processor
│   └── 📂 utils/                         # Helper functions
│       ├── 📄 __init__.py
│       ├── 📄 data_validation.py
│       └── 📄 file_operations.py
│
├── 📂 docs/                              # Documentation and guides
│   ├── 📄 PIPELINE_ARCHITECTURE.md      # Complete pipeline documentation
│   ├── 📄 data_dictionary.md            # Legacy data dictionary
│   ├── 📄 quality_assurance_checklist.md # Data quality procedures
│   └── 📄 workflow_guide.md             # Development workflow
│
├── 📂 outputs/                           # Final analysis-ready outputs
│   ├── 📂 analysis_ready/               # Excel files for dashboards
│   │   ├── 📄 institution_directory.xlsx # 6,163 institutions
│   │   ├── 📄 integrated_cost_data.xlsx  # 3,419 cost records
│   │   ├── 📄 cost_scenarios.xlsx        # 22,645 scenarios
│   │   ├── 📄 tuition_trends.xlsx        # 13,593 trend points
│   │   └── 📄 data_dictionary.json       # Complete metadata
│   └── 📂 reports/                      # Quality and validation reports
│       ├── 📄 pipeline_execution_report.md
│       ├── 📄 data_quality_summary.json
│       └── 📄 validation_results.json
│
└── 📂 dashboards/                        # Platform-specific implementations
    │
    ├── 📂 powerbi/                      # Power BI foundation (future VA project)
    │   ├── 📄 BUILD_DASHBOARD_NOW.md    # Complete implementation guide
    │   ├── 📄 DAX_MEASURES.txt          # 60+ DAX measures library
    │   ├── 📄 POWER_BI_GUIDE.md         # Setup and configuration
    │   ├── 📄 POWER_BI_SETUP.md         # Installation instructions
    │   ├── 📂 themes/                   # Custom Power BI themes
    │   │   └── 📄 education_theme.json   # Higher education color palette
    │   └── 📂 templates/                # Dashboard page templates
    │       └── 📄 README.md             # Template documentation
    │
    └── 📂 tableau/                      # Tableau implementation (current focus)
        ├── 📄 README.md                 # Complete Tableau implementation guide
        ├── 📂 workbooks/               # Tableau workbook files
        │   └── 📄 README.md            # Workbook documentation
        └── 📂 templates/               # Tableau dashboard templates
            └── 📄 README.md            # Template library documentation
```

---

## 📊 **Platform-Specific Resources**

### **🎯 Current Focus: Tableau Development**
```
dashboards/tableau/
├── README.md              # 📋 Complete implementation roadmap
├── workbooks/             # 📊 Main dashboard files (to be created)
│   ├── ipeds_cost_analysis.twb        # Main 5-page dashboard
│   ├── data_exploration.twb           # Development workbook
│   └── ipeds_data_source.tds          # Configured data connections
└── templates/             # 🎨 Reusable templates and standards
    ├── dashboard_layouts/             # Page layout templates
    ├── chart_templates/              # Standard chart configurations
    └── data_connections/             # Data source templates
```

### **🔮 Future: Power BI VA Project**
```
dashboards/powerbi/
├── BUILD_DASHBOARD_NOW.md  # 📋 Step-by-step implementation
├── DAX_MEASURES.txt        # 🔢 60+ calculated measures
├── themes/                 # 🎨 Professional styling
│   └── education_theme.json         # Color palette and formatting
├── templates/              # 📄 Page layout templates
│   ├── executive_overview.json      # KPI dashboard template
│   ├── cost_comparison.json         # Analysis page template
│   └── geographic_analysis.json     # Map-based template
└── POWER_BI_SETUP.md       # ⚙️ Installation and configuration
```

---

## 🗃️ **Data Flow Architecture**

### **Stage 1: Raw → Processed**
```
data/raw/*.csv → scripts/prepare_data_proper_pipeline.py → data/processed/*.csv
```

### **Stage 2: Processed → Analysis Ready**  
```
data/processed/*.csv → scripts/prepare_data_proper_pipeline.py → outputs/analysis_ready/*.xlsx
```

### **Stage 3: Analysis Ready → Dashboards**
```
outputs/analysis_ready/*.xlsx → Tableau/Power BI → Interactive Dashboards
```

---

## 📋 **Key Files by Use Case**

### **🚀 Getting Started**
- `README.md` - Project overview and strategy
- `PROJECT_STATUS.md` - Current status and immediate next steps
- `EXECUTION_GUIDE.md` - Quick start instructions

### **📊 Data Analysis**  
- `outputs/analysis_ready/*.xlsx` - Ready-to-use datasets
- `outputs/analysis_ready/data_dictionary.json` - Complete field definitions
- `docs/PIPELINE_ARCHITECTURE.md` - Technical documentation

### **🎨 Tableau Development**
- `dashboards/tableau/README.md` - Implementation roadmap
- `dashboards/tableau/workbooks/` - Dashboard development area
- `outputs/analysis_ready/` - Data source files

### **🔮 Future Power BI VA Project**
- `dashboards/powerbi/BUILD_DASHBOARD_NOW.md` - Complete guide
- `dashboards/powerbi/DAX_MEASURES.txt` - Calculated measures
- `dashboards/powerbi/themes/` - Styling and branding

### **⚙️ Development & Maintenance**
- `scripts/prepare_data_proper_pipeline.py` - Main processing script  
- `docs/quality_assurance_checklist.md` - Data validation procedures
- `.git/` - Complete version control history

---

## 🔄 **File Maintenance Schedule**

### **Annual Updates** (September/October)
- `data/raw/` - Download new IPEDS datasets
- `outputs/analysis_ready/` - Regenerate analysis files
- Tableau/Power BI dashboards - Refresh with new data

### **As Needed**
- `docs/` - Update documentation for process changes
- `scripts/` - Enhance pipeline for new requirements
- `dashboards/` - Add new features and visualizations

---

## 📞 **Quick Reference**

### **Need data?** → `outputs/analysis_ready/`
### **Building Tableau dashboard?** → `dashboards/tableau/README.md`  
### **Future Power BI project?** → `dashboards/powerbi/BUILD_DASHBOARD_NOW.md`
### **Technical details?** → `docs/PIPELINE_ARCHITECTURE.md`
### **Current status?** → `PROJECT_STATUS.md`

---

**📁 File structure optimized for dual-platform dashboard development!** 🎯📊