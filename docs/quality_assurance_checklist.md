# Quality Assurance Checklist for IPEDS Data Analysis

## Pre-Analysis Data Quality Verification

### ✅ Dataset Acquisition Checklist

#### File Download Verification
- [ ] **DRVIC2023.xlsx** downloaded successfully
  - [ ] File size approximately 79 MB
  - [ ] No corruption warnings during download
  - [ ] File opens without errors in Excel/pandas
  
- [ ] **HD2023.xlsx** downloaded successfully
  - [ ] File size approximately 75 MB
  - [ ] Contains institutional directory information
  - [ ] UNITID column present for linking
  
- [ ] **SFAV2223.xlsx** downloaded successfully (optional)
  - [ ] File size approximately 25 MB
  - [ ] Contains military/veteran benefit data
  - [ ] UNITID column present for linking

#### File Integrity Checks
- [ ] All datasets contain expected UNITID values
- [ ] No duplicate UNITID entries within datasets
- [ ] File timestamps indicate recent IPEDS data releases
- [ ] Data dictionary files downloaded alongside data files

---

## 📊 Statistical Validation Checklist

### DRVIC2023 Variable Validation

#### Historical Tuition Variables (2020-2024)
- [ ] **TUFEYR0 (2020-21)**: 
  - [ ] Sample size: ~3,376 institutions ± 10%
  - [ ] Mean: ~$16,356 ± 15%
  - [ ] Range: $480-$61,671 (±20% tolerance)
  
- [ ] **TUFEYR1 (2021-22)**:
  - [ ] Sample size: ~3,394 institutions ± 10%
  - [ ] Mean: ~$16,668 ± 15%
  - [ ] Range: $480-$63,583 (±20% tolerance)
  
- [ ] **TUFEYR2 (2022-23)**:
  - [ ] Sample size: ~3,404 institutions ± 10%
  - [ ] Mean: ~$17,181 ± 15%
  - [ ] Range: $480-$66,490 (±20% tolerance)
  
- [ ] **TUFEYR3 (2023-24)**:
  - [ ] Sample size: ~3,419 institutions ± 10%
  - [ ] Mean: ~$17,665 ± 15%
  - [ ] Range: $600-$69,330 (±20% tolerance)

#### Cost of Attendance Variables (2023-24)

**On-Campus Living Costs:**
- [ ] **CINDON/CINSON/COTSON**:
  - [ ] Sample size: ~1,959 institutions ± 10%
  - [ ] Mean range: $40,000-$44,000
  - [ ] Range: $9,010-$93,512 (±20% tolerance)
  - [ ] Available only for institutions with housing

**Off-Campus Living Costs:**
- [ ] **CINDOFF/CINSOFF/COTSOFF**:
  - [ ] Sample size: ~3,352 institutions ± 5%
  - [ ] Mean range: $35,000-$39,000
  - [ ] Range: $3,601-$93,512 (±20% tolerance)

**Living with Family Costs:**
- [ ] **CINDFAM/CINSFAM/COTSFAM**:
  - [ ] Sample size: ~3,356 institutions ± 5%
  - [ ] Mean range: $23,000-$27,000
  - [ ] Range: $1,600-$78,678 (±20% tolerance)

---

## 🔍 Logical Consistency Validation

### Cost Hierarchy Checks
- [ ] **Residency Cost Ordering**: Out-of-state ≥ In-state ≥ In-district
  - [ ] On-campus: COTSON ≥ CINSON ≥ CINDON
  - [ ] Off-campus: COTSOFF ≥ CINSOFF ≥ CINDOFF  
  - [ ] With family: COTSFAM ≥ CINSFAM ≥ CINDFAM
  - [ ] Violations < 5% of comparable cases

### Living Situation Checks
- [ ] **Typical Cost Ordering**: On-campus ≥ Off-campus ≥ With family
  - [ ] In-state: CINSON ≥ CINSOFF ≥ CINSFAM
  - [ ] Out-of-state: COTSON ≥ COTSOFF ≥ COTSFAM
  - [ ] Major violations (>$5,000 difference) flagged for review

### Historical Trend Validation
- [ ] **Tuition Progression**: Generally increasing trend 2020-2024
  - [ ] TUFEYR3 ≥ TUFEYR2 ≥ TUFEYR1 ≥ TUFEYR0 for majority of institutions
  - [ ] Decreases > 10% flagged for review
  - [ ] Average growth rate 2-5% annually

---

## 📋 Data Completeness Assessment

### Missing Data Pattern Analysis
- [ ] **Expected Missing Patterns Confirmed**:
  - [ ] On-campus costs missing for non-residential institutions
  - [ ] Missing data consistent across related variables
  - [ ] No unexpected systematic gaps

### Coverage Requirements
- [ ] **Minimum Institution Coverage**:
  - [ ] DRVIC2023: ≥3,300 institutions with cost data
  - [ ] HD2023: ≥3,400 institutions with directory info
  - [ ] Successful merge: ≥3,200 institutions

### Variable Completeness
- [ ] **Required Variables Present**:
  - [ ] All 13 cost variables in DRVIC2023
  - [ ] All 4 tuition trend variables
  - [ ] Essential HD2023 variables (UNITID, INSTNM, STABBR, SECTOR)

---

## 🔧 Data Processing Quality Checks

### Data Type Validation
- [ ] **Numeric Variables**:
  - [ ] All cost/tuition variables converted to numeric
  - [ ] No text values in numeric columns
  - [ ] Negative values properly handled (converted to NaN)
  - [ ] Extreme outliers flagged (>$150,000)

### Calculated Field Validation  
- [ ] **Growth Rate Calculations**:
  - [ ] Tuition growth rates within reasonable range (-10% to +15%)
  - [ ] No division by zero errors
  - [ ] Missing values handled appropriately

### Geographic and Categorical Mapping
- [ ] **State/Region Mapping**:
  - [ ] All state codes mapped to regions
  - [ ] No unmapped or invalid state codes
  - [ ] Region distribution reflects US geography

- [ ] **Institution Type Mapping**:
  - [ ] All SECTOR codes mapped to simplified categories
  - [ ] Distribution matches expected higher ed landscape

---

## 📈 Analysis-Ready Dataset Validation

### Final Dataset Structure
- [ ] **Integrated Cost Data**:
  - [ ] Primary key (UNITID) unique and complete
  - [ ] All expected variables present
  - [ ] Calculated fields properly computed
  - [ ] Data types appropriate for analysis

### Scenario Analysis Tables
- [ ] **Cost Scenarios Dataset**:
  - [ ] One row per institution-scenario combination
  - [ ] All 9 cost scenarios represented where data exists
  - [ ] Proper categorization of residency/living variables

- [ ] **Tuition Trends Dataset**:
  - [ ] One row per institution-year combination
  - [ ] Historical progression properly structured
  - [ ] Growth rates calculated and validated

---

## 📊 Dashboard Readiness Checklist

### File Format Verification
- [ ] **Excel Export Quality**:
  - [ ] All datasets exported to .xlsx format
  - [ ] Proper column headers and data types
  - [ ] No truncation of large numbers
  - [ ] Compatible with Power BI/Tableau import

- [ ] **CSV Export Quality**:
  - [ ] UTF-8 encoding for special characters
  - [ ] Consistent delimiter usage
  - [ ] Proper handling of null values

### Documentation Completeness
- [ ] **Data Dictionary Created**:
  - [ ] All variables documented with definitions
  - [ ] Statistical summaries included
  - [ ] Analysis guidance provided

- [ ] **Preparation Summary**:
  - [ ] Processing steps documented
  - [ ] Data transformations logged
  - [ ] Quality issues noted and resolved

---

## 🚨 Critical Issues Protocol

### Mandatory Stops - Do Not Proceed if:
- [ ] **Data Integrity Issues**:
  - ❌ Missing core datasets (DRVIC2023 or HD2023)
  - ❌ > 20% deviation from expected statistical ranges
  - ❌ > 10% of institutions fail logical consistency checks
  - ❌ Critical variables missing (UNITID, cost variables)

### Warning Conditions - Investigate Before Proceeding:
- [ ] **Quality Concerns**:
  - ⚠️ 10-20% deviation from expected ranges
  - ⚠️ 5-10% logical consistency violations
  - ⚠️ Unusual missing data patterns
  - ⚠️ Significant changes from previous IPEDS releases

---

## ✅ Final Approval Checklist

### Analysis Authorization
- [ ] All statistical validations passed or documented
- [ ] Logical consistency checks completed
- [ ] Data completeness requirements met
- [ ] Processing quality verified
- [ ] Documentation complete and accurate

### Stakeholder Sign-off
- [ ] **Data Analyst**: Data preparation quality approved
- [ ] **Subject Matter Expert**: Educational domain validation complete
- [ ] **Dashboard Developer**: Format and structure requirements met

**Approval Date**: ________________

**Approved By**: ________________

**Notes/Exceptions**: 
_________________________________
_________________________________
_________________________________

---

## 📅 Maintenance Schedule

### Regular Quality Reviews
- **Monthly**: Review processing logs for errors
- **Quarterly**: Validate against new IPEDS releases
- **Annually**: Update expected ranges and benchmarks

### Documentation Updates
- **As Needed**: Update checklist based on new requirements
- **Annually**: Review and revise quality standards
- **With Data Updates**: Update expected statistical ranges

This quality assurance framework ensures reliable, accurate data for higher education cost analysis and dashboard development.