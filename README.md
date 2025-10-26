# IPEDS Higher Education Cost Analysis - Power BI Dashboard Project

## Project Overview

This project provides a comprehensive Power BI dashboard for analyzing higher education costs using IPEDS data, covering 3,400+ institutions across multiple cost scenarios and academic years (2020-2024). Features interactive visualizations, cost comparisons, and trend analysis optimized for Power BI Desktop and Service.

## Project Structure

```
IPEDS_Analysis/
├── data/
│   ├── raw/                 # Original downloaded datasets
│   └── processed/           # Cleaned and prepared datasets
├── scripts/
│   ├── download_data.py     # Data download automation
│   ├── validate_data.py     # Data quality assessment
│   ├── prepare_data.py      # Data cleaning and preparation
│   └── utils/               # Helper functions
├── documentation/
│   ├── data_dictionaries/   # Variable definitions and metadata
│   ├── preparation_logs/    # Data preparation documentation
│   └── quality_reports/     # Data quality assessment reports
├── outputs/
│   ├── analysis_ready/      # Final datasets for dashboard
│   └── reports/            # Analysis and validation reports
└── dashboards/             # Dashboard development files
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

## 🎯 **Next Steps**
1. **✅ Data Pipeline Complete** - All datasets prepared and validated
2. **🚀 Power BI Setup** - Follow setup guide to create dashboard
3. **📊 Dashboard Deployment** - Publish to Power BI Service
4. **📈 Advanced Features** - Add custom visuals and drill-throughs

## 📞 **Support**
For issues or questions:
- **Power BI Setup**: Check `dashboards/POWER_BI_SETUP.md`
- **Data Issues**: Review `quality_assurance_checklist.md`
- **DAX Problems**: Reference `dashboards/DAX_MEASURES.txt`
- **General Troubleshooting**: Examine log outputs

## 📋 **Documentation**

For detailed information, see the `documentation/` folder containing:
- Data dictionaries and variable definitions
- Data preparation workflow documentation  
- Quality assurance reports and validation results

This comprehensive system provides everything needed for professional Power BI dashboard development with IPEDS higher education cost data! 🎓📊📈