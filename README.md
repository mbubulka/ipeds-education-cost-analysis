# IPEDS Higher Education Cost Analysis - Multi-Platform Dashboard Project

## Project Overview

This project provides comprehensive analysis of higher education costs using IPEDS data, covering 3,400+ institutions across multiple cost scenarios and academic years (2020-2024). 

## 🎯 **Dual Platform Strategy**

### **Platform 1: Tableau - Exploratory Analysis** 📊
- **Purpose**: Research-focused cost trend exploration and institutional comparisons
- **Strengths**: Superior geographic mapping, time series analysis, and data exploration
- **Target Audience**: Researchers, analysts, policy makers
- **Use Case**: "What are the national trends in higher education costs?"

### **Platform 2: Power BI - Decision Support** 🎖️ 
- **Purpose**: Veterans Affairs GI Bill Decision Aid (separate future project)
- **Strengths**: Guided workflows, benefit calculations, decision support tools
- **Target Audience**: Veterans and military personnel choosing education benefits
- **Use Case**: "Which school and GI Bill option is best for my situation?"

## 📁 **Current Project Status**
- ✅ **Data Pipeline**: Complete two-stage processing (Raw → Processed → Analysis Ready)
- ✅ **Power BI Foundation**: Complete with DAX measures and dashboard framework
- 🔄 **Next Phase**: Tableau implementation for IPEDS cost analysis
- 📋 **Future**: Separate VA GI Bill Decision Aid in Power BI

## Project Structure

```
IPEDS_Analysis/
├── data/
│   ├── raw/                 # Original IPEDS datasets (downloaded)
│   └── processed/           # Intermediate cleaned datasets (stage 1)
├── scripts/
│   ├── download_data.py     # Automated IPEDS data download
│   ├── validate_data.py     # Data quality validation
│   ├── prepare_data_proper_pipeline.py  # Two-stage pipeline (CURRENT)
│   └── utils/               # Helper functions and utilities
├── docs/
│   ├── PIPELINE_ARCHITECTURE.md    # Two-stage pipeline documentation
│   ├── data_dictionaries/          # Variable definitions and metadata
│   └── preparation_logs/           # Processing documentation
├── outputs/
│   └── analysis_ready/            # Final Excel files for both platforms
│       ├── institution_directory.xlsx    # 6,163 institutions
│       ├── integrated_cost_data.xlsx     # 3,419 cost records  
│       ├── cost_scenarios.xlsx           # 22,645 scenarios
│       └── tuition_trends.xlsx           # 13,593 trend points
└── dashboards/
    ├── powerbi/                   # Power BI assets (foundation only)
    │   ├── BUILD_DASHBOARD_NOW.md # Complete Power BI implementation guide
    │   ├── themes/                # Custom Power BI themes
    │   └── DAX_MEASURES.txt       # 60+ DAX measures library
    └── tableau/                   # Future Tableau implementation
        └── [TO BE CREATED]        # Tableau workbooks and guides
```

## Dataset Components

### Primary Datasets
- **DRVIC2023**: Comprehensive cost of attendance data (3×3 cost framework)
- **HD2023**: Institutional directory and characteristics
- **SFAV2223**: Military servicemembers and veteran benefits data

### Key Variables

#### Historical Tuition Trends (2020-2024)
- `TUFEYR0`: 2020-21 tuition and fees
- `TUFEYR1`: 2021-22 tuition and fees  
- `TUFEYR2`: 2022-23 tuition and fees
- `TUFEYR3`: 2023-24 tuition and fees

#### Cost of Attendance Matrix (2023-24)
**On-Campus Living:**
- `CINDON`: In-district students on campus
- `CINSON`: In-state students on campus  
- `COTSON`: Out-of-state students on campus

**Off-Campus Living (Not with Family):**
- `CINDOFF`: In-district students off campus
- `CINSOFF`: In-state students off campus
- `COTSOFF`: Out-of-state students off campus

**Living with Family:**
- `CINDFAM`: In-district students with family
- `CINSFAM`: In-state students with family
- `COTSFAM`: Out-of-state students with family

## Data Coverage Statistics

| Variable | Institutions | Mean Cost | Range |
|----------|-------------|-----------|--------|
| TUFEYR3 (2023-24) | 3,419 | $17,665 | $600-$69,330 |
| On-campus costs | 1,959 | $40,000+ | $9,010-$93,512 |
| Off-campus costs | 3,352 | $35,000+ | $3,601-$93,512 |
| Family living | 3,356 | $23,000+ | $1,600-$78,678 |

## Getting Started

### **Proper Two-Stage Pipeline**
```
Raw Data → Processed Data → Analysis Ready
```

1. **Environment Setup**: Install required Python packages
2. **Data Download**: Run `scripts/download_missing.py` to acquire datasets
3. **Data Pipeline**: Execute `scripts/prepare_data_proper_pipeline.py` 
   - **Stage 1**: Raw → Processed (data cleaning & standardization)
   - **Stage 2**: Processed → Analysis Ready (dashboard optimization)
4. **Dashboard Development**: Use optimized datasets in `outputs/analysis_ready/`

### **Pipeline Architecture Benefits**
- ✅ **Better Data Governance** - Clear separation of cleaning vs. optimization
- ✅ **Easier Debugging** - Intermediate files preserved for troubleshooting  
- ✅ **Reusable Datasets** - Processed data can feed multiple output formats
- ✅ **Industry Best Practices** - Follows standard data engineering patterns

📋 **Detailed Pipeline Documentation**: See `docs/PIPELINE_ARCHITECTURE.md`

## Quality Assurance

- Comprehensive data validation against expected ranges
- Historical trend verification
- Cost calculation validation
- Missing data pattern documentation
- Geographic data integration verification

## Analysis Focus Areas

- Multi-scenario cost comparison analysis
- Historical tuition inflation trends
- Geographic cost variations
- Military context analysis
- Institutional characteristic impacts

---

## 🚀 **Power BI Implementation**

### **Quick Start Guide**
1. **📊 Setup Dashboard**: Follow `dashboards/POWER_BI_SETUP.md`
2. **🎨 Apply Theme**: Use `dashboards/powerbi/themes/education_theme.json`
3. **📏 Add Measures**: Copy from `dashboards/DAX_MEASURES.txt`
4. **📋 Create Pages**: Use templates in `dashboards/powerbi/templates/`

### **Power BI Files Ready**
- ✅ **Complete Implementation Guide**: `dashboards/POWER_BI_GUIDE.md`
- ✅ **Step-by-Step Setup**: `dashboards/POWER_BI_SETUP.md`
- ✅ **DAX Measures Library**: `dashboards/DAX_MEASURES.txt`
- ✅ **Custom Theme**: `dashboards/powerbi/themes/education_theme.json`
- ✅ **Page Templates**: `dashboards/powerbi/templates/`

### **Dashboard Architecture**
```
📊 5-Page Power BI Dashboard:
├── 📈 Executive Overview (KPIs + National trends)
├── 🔍 Cost Comparison Explorer (Interactive analysis)
├── 🗺️ Geographic Analysis (State/regional deep dive)
├── 📊 Trend Analysis (Historical patterns)
└── 🏫 Institution Finder (Search & compare schools)
```

### **Data Model Optimized**
- **4 Connected Tables**: Institution directory, cost data, scenarios, trends
- **60+ DAX Measures**: KPIs, trends, geographic, comparative analysis
- **Mobile Responsive**: Optimized layouts for all devices
- **Performance Tuned**: Aggregations and optimized relationships

---

## 🎯 **Implementation Roadmap**

### **Phase 1: COMPLETED ✅**
- ✅ **Two-Stage Data Pipeline**: Raw → Processed → Analysis Ready
- ✅ **Power BI Foundation**: DAX measures, themes, templates created
- ✅ **Data Quality Validation**: 4 datasets prepared (27K+ total records)
- ✅ **Git Repository**: Version control and documentation complete

### **Phase 2: CURRENT FOCUS 🔄**
- 🔄 **Tableau Development**: Create IPEDS cost analysis dashboard
  - Import analysis-ready Excel files
  - Build geographic and trend visualizations  
  - Implement interactive cost comparison tools
  - Optimize for exploratory data analysis

### **Phase 3: FUTURE 📋**
- 📋 **VA GI Bill Decision Aid**: Separate Power BI project
  - Veteran-specific data integration
  - Benefit calculation engines
  - School selection decision trees
  - BAH and Yellow Ribbon analysis

## 📊 **Platform-Specific Resources**

### **For Tableau Development:**
- **Data Source**: `outputs/analysis_ready/*.xlsx` (4 Excel files)
- **Documentation**: `docs/PIPELINE_ARCHITECTURE.md`
- **Data Dictionary**: `outputs/analysis_ready/data_dictionary.json`

### **For Power BI (Future VA Project):**
- **Foundation**: `dashboards/powerbi/` (themes, DAX library, templates)
- **Setup Guide**: `dashboards/BUILD_DASHBOARD_NOW.md`
- **60+ DAX Measures**: `dashboards/DAX_MEASURES.txt`

## 📞 **Support & Documentation**
- **Pipeline Questions**: `docs/PIPELINE_ARCHITECTURE.md`
- **Data Issues**: `outputs/analysis_ready/data_dictionary.json`
- **Power BI Foundation**: `dashboards/BUILD_DASHBOARD_NOW.md`
- **DAX Problems**: Reference `dashboards/DAX_MEASURES.txt`
- **General Troubleshooting**: Examine log outputs

## 📋 **Documentation**

For detailed information, see the `documentation/` folder containing:
- Data dictionaries and variable definitions
- Data preparation workflow documentation  
- Quality assurance reports and validation results

This comprehensive system provides everything needed for professional Power BI dashboard development with IPEDS higher education cost data! 🎓📊📈