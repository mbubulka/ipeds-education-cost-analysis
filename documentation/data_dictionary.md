# IPEDS Variable Dictionary and Metadata

## Dataset Overview

This document provides comprehensive definitions and metadata for all variables in the IPEDS higher education cost analysis project.

## Primary Dataset: DRVIC2023 (Derived Variables for Institutional Characteristics)

### Institution Identifier
| Variable | Label | Description | Type | Notes |
|----------|-------|-------------|------|-------|
| UNITID | Institution ID | Unique identification number for each institution | Integer | Primary key for all IPEDS datasets |

### Historical Tuition and Fees (2020-2024)

| Variable | Label | Academic Year | Description | Expected Range |
|----------|-------|---------------|-------------|----------------|
| TUFEYR0 | Tuition 2020-21 | 2020-21 | Published tuition and required fees | $480 - $61,671 |
| TUFEYR1 | Tuition 2021-22 | 2021-22 | Published tuition and required fees | $480 - $63,583 |
| TUFEYR2 | Tuition 2022-23 | 2022-23 | Published tuition and required fees | $480 - $66,490 |
| TUFEYR3 | Tuition 2023-24 | 2023-24 | Published tuition and required fees | $600 - $69,330 |

**Statistical Summary (2023-24)**:
- Sample Size: 3,419 institutions
- Mean: $17,665
- Represents total cost for full-time, first-year students

### Cost of Attendance Matrix (2023-24)

The dataset employs a **3×3 framework** covering different residency statuses and living situations:

#### On-Campus Living Costs
| Variable | Label | Residency | Description | Expected Range |
|----------|-------|-----------|-------------|----------------|
| CINDON | In-District On-Campus | In-District | Total cost for in-district students living on campus | $9,010 - $93,512 |
| CINSON | In-State On-Campus | In-State | Total cost for in-state students living on campus | $9,010 - $93,512 |
| COTSON | Out-of-State On-Campus | Out-of-State | Total cost for out-of-state students living on campus | $9,010 - $93,512 |

**Coverage**: 1,959 institutions (institutions with on-campus housing only)
**Components**: Tuition + Books + On-campus room/board + Other on-campus expenses

#### Off-Campus Living Costs (Not with Family)
| Variable | Label | Residency | Description | Expected Range |
|----------|-------|-----------|-------------|----------------|
| CINDOFF | In-District Off-Campus | In-District | Total cost for in-district students living off campus | $3,601 - $93,512 |
| CINSOFF | In-State Off-Campus | In-State | Total cost for in-state students living off campus | $3,601 - $93,512 |
| COTSOFF | Out-of-State Off-Campus | Out-of-State | Total cost for out-of-state students living off campus | $3,601 - $93,512 |

**Coverage**: 3,352 institutions
**Components**: Tuition + Books + Off-campus room/board + Other off-campus expenses

#### Living with Family Costs
| Variable | Label | Residency | Description | Expected Range |
|----------|-------|-----------|-------------|----------------|
| CINDFAM | In-District with Family | In-District | Total cost for in-district students living with family | $1,600 - $78,678 |
| CINSFAM | In-State with Family | In-State | Total cost for in-state students living with family | $1,600 - $78,678 |
| COTSFAM | Out-of-State with Family | Out-of-State | Total cost for out-of-state students living with family | $1,600 - $78,678 |

**Coverage**: 3,356 institutions
**Components**: Tuition + Books + Other family expenses (no room/board costs)

## Supporting Dataset: HD2023 (Institutional Directory)

### Core Institution Information
| Variable | Label | Description | Type | Notes |
|----------|-------|-------------|------|-------|
| UNITID | Institution ID | Unique identification number | Integer | Links to DRVIC2023 |
| INSTNM | Institution Name | Official name of the institution | Text | Clean, standardized names |
| STABBR | State Abbreviation | Two-letter state code | Text | Uppercase, standardized |
| SECTOR | Sector Code | Institution sector classification | Integer | See sector mapping below |

### Institutional Classification Codes (SECTOR)
| Code | Description | Category |
|------|-------------|----------|
| 1 | Public, 4-year or above | Public 4-year |
| 2 | Private not-for-profit, 4-year or above | Private 4-year |
| 3 | Private for-profit, 4-year or above | Private 4-year |
| 4 | Public, 2-year | Public 2-year |
| 5 | Private not-for-profit, 2-year | Private 2-year |
| 6 | Private for-profit, 2-year | Private 2-year |
| 7 | Public, less-than 2-year | Public sub-2-year |
| 8 | Private not-for-profit, less-than 2-year | Private sub-2-year |
| 9 | Private for-profit, less-than 2-year | Private sub-2-year |

## Calculated Variables (Added During Processing)

### Tuition Growth Analysis
| Variable | Label | Description | Formula |
|----------|-------|-------------|---------|
| Tuition_Growth_2021 | 2020-21 to 2021-22 Growth | Year-over-year percentage change | ((TUFEYR1 - TUFEYR0) / TUFEYR0) * 100 |
| Tuition_Growth_2022 | 2021-22 to 2022-23 Growth | Year-over-year percentage change | ((TUFEYR2 - TUFEYR1) / TUFEYR1) * 100 |
| Tuition_Growth_2023 | 2022-23 to 2023-24 Growth | Year-over-year percentage change | ((TUFEYR3 - TUFEYR2) / TUFEYR2) * 100 |
| Tuition_Growth_Total | Total 4-Year Growth | Total percentage change 2020-2024 | ((TUFEYR3 - TUFEYR0) / TUFEYR0) * 100 |

### Cost Differentials
| Variable | Label | Description | Interpretation |
|----------|-------|-------------|----------------|
| OutOfState_Premium_OnCampus | Out-of-State Premium (On-Campus) | Additional cost for out-of-state students | COTSON - CINSON |
| OutOfState_Premium_OffCampus | Out-of-State Premium (Off-Campus) | Additional cost for out-of-state students | COTSOFF - CINSOFF |
| OutOfState_Premium_WithFamily | Out-of-State Premium (With Family) | Additional cost for out-of-state students | COTSFAM - CINSFAM |
| InState_OnCampus_vs_OffCampus | On-Campus Premium (In-State) | Additional cost for on-campus living | CINSON - CINSOFF |
| InState_OffCampus_vs_Family | Off-Campus Premium (In-State) | Additional cost for off-campus living | CINSOFF - CINSFAM |

### Geographic Classifications
| Variable | Label | Description | Values |
|----------|-------|-------------|--------|
| Region | Census Region | Geographic region classification | Northeast, Midwest, South, West |

**Region Mapping**:
- **Northeast**: CT, ME, MA, NH, RI, VT, NJ, NY, PA
- **Midwest**: IL, IN, MI, OH, WI, IA, KS, MN, MO, NE, ND, SD
- **South**: DE, FL, GA, MD, NC, SC, VA, DC, WV, AL, KY, MS, TN, AR, LA, OK, TX
- **West**: AZ, CO, ID, MT, NV, NM, UT, WY, AK, CA, HI, OR, WA

### Institution Type Simplification
| Variable | Label | Description | Mapping |
|----------|-------|-------------|---------|
| Institution_Type | Simplified Institution Type | Condensed sector categories | See mapping below |

**Type Mapping**:
- **Public 4-year**: SECTOR codes 1, 2
- **Private 4-year**: SECTOR code 3
- **Public 2-year**: SECTOR codes 4, 5
- **Private 2-year**: SECTOR codes 6, 7
- **Other**: All other codes

## Target Population Definition

All cost and tuition variables apply to:
- **Full-time students**: 12+ semester credits, 12+ quarter credits, or 24+ clock hours per week
- **First-time, first-year students**: Attending any institution for the first time at undergraduate level
- **Degree/certificate seeking**: Enrolled in formal programs leading to credentials
- **Full academic year**: September to June timeframe (traditional academic year)

## Data Quality Indicators

### Missing Data Patterns
- **On-campus costs**: Available only for institutions offering residential facilities (~1,960 institutions)
- **Off-campus costs**: Available for nearly all institutions (~3,350 institutions)
- **Family living costs**: Available for nearly all institutions (~3,350 institutions)

### Statistical Validation Ranges
All cost variables should fall within documented ranges. Values outside these ranges may indicate:
- Data entry errors
- Special institutional circumstances
- Updated IPEDS reporting changes

### Logical Consistency Rules
1. **Cost Hierarchy**: Out-of-state ≥ In-state ≥ In-district (for same living situation)
2. **Living Cost Order**: Typically On-campus ≥ Off-campus ≥ With-family
3. **Tuition Trends**: Generally increasing over time (2020-2024)

## Analysis Applications

### Dashboard Visualizations
- **Cost Comparison**: Multi-scenario cost analysis by institution characteristics
- **Geographic Analysis**: State and regional cost variations
- **Trend Analysis**: Historical tuition progression and growth rates
- **Affordability Metrics**: Cost differentials and premium calculations

### Statistical Analysis
- **Correlation Analysis**: Relationships between institution type and costs
- **Regression Modeling**: Predictors of cost variation
- **Time Series Analysis**: Tuition inflation patterns
- **Cluster Analysis**: Institution groupings by cost profiles

This comprehensive variable dictionary ensures consistent interpretation and application of IPEDS higher education cost data across all analysis and visualization activities.