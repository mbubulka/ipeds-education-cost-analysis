# IPEDS Higher Education Cost Analysis
## Interactive Dashboard Portfolio Project

### 🎯 Project Overview
Comprehensive analysis of U.S. higher education costs using IPEDS (Integrated Postsecondary Education Data System) data, featuring dual-platform dashboard implementations in Tableau and Power BI for different analytical purposes.

## 📊 Live Dashboards

### Tableau Public - Interactive Higher Education Cost Explorer ✅ COMPLETE
- **Interactive U.S. map** with state-level cost aggregations and hover details
- **Dynamic filtering system**: Institution type, geographic region, and cost range sliders
- **Enhanced tooltips** showing institutional details, costs, and regional context  
- **Trend analysis**: 4-year tuition cost changes (2020-2024) integrated into map view
- **Institution-level details**: Bar charts showing annual tuition & fees by school
- **Professional formatting**: Currency displays, realistic cost ranges, clean design
- **Real-time interactivity**: All filters update visualizations simultaneously
- **📊 Live Dashboard**: [View on Tableau Public](https://public.tableau.com/shared/5H2Q36NJ2?:display_count=n&:origin=viz_share_link)
- **🔗 Direct Link**: https://public.tableau.com/shared/5H2Q36NJ2?:display_count=n&:origin=viz_share_link
- **📱 Embed Ready**: Full embed code available for portfolio websites

### Power BI - VA GI Bill Decision Aid � IN DEVELOPMENT
- **Benefit calculation tool** for veterans comparing education options
- **Cost vs. benefit analysis** using GI Bill entitlements
- **Decision support interface** for program selection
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
## 🗂️ Data Architecture

### Datasets Processed
- **6,163 institutions** across all U.S. states and territories
- **22,645 cost scenarios** with multiple calculation methods  
- **13,595 trend records** spanning 2020-2024
- **3,419 institutions** with complete cost data

### Key Metrics
- **Cost Range**: $1,600 - $78,678 annual total cost
- **Geographic Coverage**: 50 states + U.S. territories
- **Institution Types**: Public 4-year, Private 4-year, 2-year colleges
- **Time Series**: 4 years of tuition trend data

## 🛠️ Technical Implementation

### Data Pipeline
```
Raw IPEDS Data → Python ETL → Analysis-Ready Files → Dashboard Tools
```

### File Structure
```
IPEDS_Analysis/
├── outputs/analysis_ready/     # Clean datasets for dashboard use
│   ├── integrated_cost_data.xlsx
│   ├── tuition_trends.xlsx  
│   ├── cost_scenarios.xlsx
│   └── institution_directory.xlsx
├── dashboards/tableau/         # Tableau implementation
├── dashboards/powerbi/         # Power BI implementation
└── README.md                   # Project documentation
```

## 🌐 Published Dashboard

### Live Tableau Public Dashboard
**Direct Access**: https://public.tableau.com/shared/5H2Q36NJ2?:display_count=n&:origin=viz_share_link

**Key Features Available Online:**
- Full interactivity with all filters and hover tooltips
- Responsive design that works on desktop and mobile devices  
- Shareable link for portfolio presentations and interviews
- Embeddable widget for personal websites and portfolios

### Website Integration
The dashboard includes responsive embed code for seamless integration into portfolio websites, with automatic sizing based on device screen width.

---

## 📈 Key Insights & Features

### Interactive Dashboard Capabilities
- **Geographic Visualization**: State-level cost aggregations with interactive U.S. map and hover details
- **Multi-layered Filtering**: Institution type, geographic region, and realistic cost range controls
- **Enhanced Tooltips**: Formatted currency display with institutional context and regional information
- **Trend Integration**: Historical cost changes (2020-2024) accessible through interactive elements
- **Institution Discovery**: Detailed view of individual schools with annual tuition & fees
- **Cross-visualization Updates**: All charts and maps respond to filter changes simultaneously
- **Professional Design**: Clean formatting, realistic data ranges, and intuitive navigation

### Data Quality & Coverage
- **Comprehensive Dataset**: 55% of all U.S. higher education institutions
- **Clean Data Pipeline**: Automated validation and error handling
- **Realistic Cost Ranges**: Filtered outliers for meaningful analysis
- **Historical Context**: 4-year trend data for temporal analysis

## 🎯 Portfolio Value

### Skills Demonstrated
- **Data Engineering**: Multi-stage ETL pipeline processing 22K+ cost scenarios and 13K+ trend records
- **Dashboard Development**: Professional interactive visualizations with advanced filtering and cross-chart updates
- **Geographic Analysis**: State-level data aggregation with interactive mapping and regional insights
- **Time Series Integration**: Historical trend analysis spanning 4 years of institutional cost data
- **User Experience Design**: Intuitive filtering, enhanced tooltips, and seamless navigation
- **Data Quality Management**: Outlier handling, realistic range validation, and professional formatting
- **Technical Documentation**: Comprehensive project documentation and portfolio presentation

### Business Applications
- **Higher Education Planning**: Cost comparison tools for students and families
- **Policy Analysis**: Geographic and institutional cost pattern identification
- **Veteran Services**: GI Bill benefit optimization (Power BI component)
- **Stakeholder Analysis**: Interactive tools for data-driven decision making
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