# Tableau Workbooks

This folder contains the main Tableau workbook files for the IPEDS Higher Education Cost Analysis project.

## Workbook Structure:

### **Main Dashboard: `ipeds_cost_analysis.twb`**
- **Page 1**: National Overview (US map, KPIs, top states)
- **Page 2**: Cost Comparison Explorer (scatter plots, distributions)  
- **Page 3**: Historical Trends (2020-2024 time series analysis)
- **Page 4**: Geographic Deep Dive (state-level detailed analysis)
- **Page 5**: Institution Finder (search and comparison tools)

### **Development Workbooks:**
- `data_exploration.twb` - Initial data analysis and validation
- `prototype_dashboards.twb` - Early concept and layout testing
- `performance_testing.twb` - Load testing and optimization

### **Supporting Files:**
- `ipeds_data_source.tds` - Configured data source connection
- `custom_calculations.twb` - Shared calculated fields library
- `tableau_extracts/` - Performance-optimized data extracts

## Data Sources:

All workbooks connect to the analysis-ready Excel files:
- `outputs/analysis_ready/institution_directory.xlsx`
- `outputs/analysis_ready/integrated_cost_data.xlsx`  
- `outputs/analysis_ready/cost_scenarios.xlsx`
- `outputs/analysis_ready/tuition_trends.xlsx`

## Version Control:

- **Development**: Work-in-progress versions (`.twb` files)
- **Production**: Published versions (Tableau Server/Online)
- **Archive**: Previous versions and backups

*Workbooks will be created during Tableau development phase.*