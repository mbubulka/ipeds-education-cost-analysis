# IPEDS Data Download and Preparation Guide

## Complete Workflow for IPEDS Educational Cost Analysis

### Overview
This guide provides step-by-step instructions for downloading, validating, and preparing IPEDS data for higher education cost analysis and dashboard development.

### Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download Data**
   ```bash
   python scripts/download_simple.py
   ```

3. **Validate Data Quality**
   ```bash
   python scripts/validate_data.py
   ```

4. **Prepare Analysis-Ready Datasets**
   ```bash
   python scripts/prepare_data.py
   ```

### Detailed Workflow

#### Phase 1: Data Acquisition
- **Script**: `scripts/download_simple.py`
- **Purpose**: Download IPEDS datasets (DRVIC2023, HD2023, SFAV2223)
- **Output**: Raw datasets in `data/raw/` directory
- **Validation**: File size checks and basic structure validation

#### Phase 2: Data Quality Assessment
- **Script**: `scripts/validate_data.py`
- **Purpose**: Comprehensive data quality validation
- **Checks**:
  - Required column presence
  - Statistical validation against expected ranges
  - Logical consistency (e.g., out-of-state costs ≥ in-state costs)
  - Missing data pattern analysis
- **Output**: Validation reports in `documentation/` directory

#### Phase 3: Data Preparation
- **Script**: `scripts/prepare_data.py`
- **Purpose**: Clean, standardize, and integrate datasets
- **Processes**:
  - Data cleaning and standardization
  - Geographic region mapping
  - Institution type categorization
  - Calculated field creation (growth rates, cost differentials)
  - Multiple analysis-ready table formats
- **Output**: Analysis-ready datasets in `outputs/analysis_ready/`

### Dataset Specifications

#### Primary Dataset: DRVIC2023
**Purpose**: Comprehensive cost of attendance data

**Key Variables**:
- **Historical Tuition (2020-2024)**: TUFEYR0, TUFEYR1, TUFEYR2, TUFEYR3
- **Cost Matrix (9 scenarios)**: 
  - On-campus: CINDON, CINSON, COTSON
  - Off-campus: CINDOFF, CINSOFF, COTSOFF  
  - With family: CINDFAM, CINSFAM, COTSFAM

**Expected Coverage**:
- Tuition data: 3,400+ institutions
- On-campus costs: ~1,960 institutions (residential institutions only)
- Off-campus costs: ~3,350 institutions
- Family living costs: ~3,350 institutions

#### Supporting Dataset: HD2023
**Purpose**: Institutional directory and characteristics
**Key Variables**: UNITID, INSTNM, STABBR, SECTOR
**Coverage**: 3,400+ institutions

#### Supplementary Dataset: SFAV2223
**Purpose**: Military servicemembers and veteran benefits
**Key Variables**: UNITID, VETBEN, MILBEN
**Coverage**: ~3,000 institutions

### Data Quality Standards

#### Statistical Validation Benchmarks
Based on IPEDS documentation, expected ranges:

**2023-24 Tuition (TUFEYR3)**:
- Sample: 3,419 institutions
- Mean: $17,665
- Range: $600 - $69,330

**Cost of Attendance Examples**:
- On-campus (in-state): Mean ~$40,260, Range $9,010 - $93,512
- Off-campus (in-state): Mean ~$35,661, Range $3,601 - $93,512
- With family (in-state): Mean ~$23,560, Range $1,600 - $78,678

#### Logical Consistency Checks
- Out-of-state costs ≥ In-state costs ≥ In-district costs
- Historical tuition shows general upward trend
- On-campus costs typically > off-campus costs > family living costs

### Output Specifications

#### Analysis-Ready Datasets

1. **integrated_cost_data.xlsx/.csv**
   - Comprehensive dataset with all variables
   - Institution-level data with calculated fields
   - Ready for detailed analysis and filtering

2. **cost_scenarios.xlsx/.csv**
   - Reshaped for scenario comparison analysis
   - One row per institution-scenario combination
   - Optimized for dashboard visualizations

3. **tuition_trends.xlsx/.csv**
   - Historical tuition data (2020-2024)
   - One row per institution-year combination
   - Includes growth rate calculations

4. **institution_directory.xlsx/.csv**
   - Clean institutional reference data
   - Geographic and type classifications
   - Lookup table for dashboard filtering

#### Documentation Files

- **data_dictionary.json**: Comprehensive variable definitions and statistics
- **validation_report.json**: Detailed quality assessment results
- **preparation_summary.txt**: Human-readable workflow summary

### Dashboard Development Guidelines

#### Recommended Visualizations

1. **Cost Comparison Dashboard**
   - Interactive filters: State, institution type, living situation
   - Comparative charts: Cost scenarios by residency status
   - Geographic maps: Average costs by state/region

2. **Tuition Trend Analysis**
   - Time series: Historical tuition progression
   - Growth rate analysis: Year-over-year changes
   - Comparative trends: By institution type and region

3. **Cost Scenario Explorer**
   - Interactive calculator: Living situation impact
   - Differential analysis: Out-of-state vs in-state premiums
   - Affordability metrics: Cost as percentage of income

#### Power BI Integration
- Use Excel files for optimal compatibility
- Implement data relationships on UNITID
- Configure automatic refresh for updated data
- Create parameterized filters for dynamic analysis

### Troubleshooting

#### Common Issues

**Download Failures**:
- Check internet connection and URL accessibility
- Verify IPEDS data center availability
- Review firewall and proxy settings

**Validation Warnings**:
- Statistical deviations may indicate data updates
- Missing data patterns are expected (e.g., on-campus costs)
- Review validation logs for specific issues

**Preparation Errors**:
- Ensure all required raw datasets are available
- Check file permissions in output directories
- Verify Python package versions

#### Support Resources
- IPEDS Data Center: https://nces.ed.gov/ipeds/datacenter/
- IPEDS Documentation: Variable definitions and methodology
- Project repository: Local documentation and issue tracking

### Maintenance Schedule

#### Data Updates
- **Annual**: New IPEDS data releases (typically fall)
- **Validation**: Re-run quality checks with each update
- **Documentation**: Update expected statistics and benchmarks

#### Pipeline Maintenance
- **Monthly**: Review log files and error patterns
- **Quarterly**: Update documentation and user guides
- **Annually**: Review and optimize data preparation workflows

This comprehensive workflow ensures reliable, high-quality data preparation for educational cost analysis and dashboard development.