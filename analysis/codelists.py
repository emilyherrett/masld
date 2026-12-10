# import ehrql function for importing codelists
from ehrql import codelist_from_csv

# LIVER COVARIATES
# PRIMARY CARE
    # masld or mash
    # masld, not mash
    # mash
    # masld specific definition
    # liver transplant
    # autoimmune liver disease
    # liver failure
    # other acute liver disease - need to be more specific here
    # compensated cirrhosis
    # hepatic decompensation
    # toxic liver disease
    # viral hepatitis
    # fibrosis
    # hepatocellular carcinoma
    # portal hypertension
    # procedures for hepatic decompensation
    # non bleeding varices
    # bleeding varices
    # ascites
    # hepatorenal syndrome
    # alcohol-related liver disease
    # congestive hepatopathy
    # genetic and metabolic liver disease
    # other chronic liver disease
    # liver referrals from primary care
    # fibrosis testing in primary care:
        # FIB-4
        # NFS
        # ELF 
    # liver function testing:
        # generic liver function testing
        # ALT
        # AST
        # AST ALT ratio
        # GGT
        # ALP
        # platelets
        # bilirubin
    # liver scans
        # HCC surveillance
        # Doppler ultrasound
        # Ultrsound elastography including fibroscan
        # Elastrography admin
        # MR elastography
        # MRI liver
        # CT liver
        # Radionuclide liver imaging
        # Ultrasound guided liver procedure
        # Standard liver ultrasound
    # liver biopsy


# SECONDARY CARE, ICD10

    # masld or mash

    # masld, not mash

    # mash

    # liver transplant

    # autoimmune liver disease

    # liver failure

    # other acute liver disease

    # cirrhosis
    nhsd/liver-cirrhosis-icd-10

    # compensated cirrhosis

    # hepatic decompensation

    # toxic liver disease

    # viral hepatitis

    # fibrosis

    # hepatocellular carcinoma

    # portal hypertension
    # procedures for hepatic decompensation
    # non bleeding varices
    # bleeding varices
    # ascites
    # hepatorenal syndrome

    # alcohol-related liver disease

    # congestive hepatopathy

    # genetic and metabolic liver disease

    # other chronic liver disease

    # liver scans
        # HCC surveillance
        # Doppler ultrasound
        # Ultrsound elastography including fibroscan
        # Elastrography admin
        # MR elastography
        # MRI liver
        # CT liver
        # Radionuclide liver imaging
        # Ultrasound guided liver procedure
        # Standard liver ultrasound



# OPCS PROCEDURES
    # liver biopsy
    # varices procedures






# COVARIATES FOR INEQUALITY 

# ethnicity codes; see category columns here: https://www.opencodelists.org/codelist/opensafely/ethnicity-snomed-0removed/22911876/
ethnicity_codes = codelist_from_csv(
  "codelists/opensafely-ethnicity-snomed-0removed.csv",
  column = "code",
  category_column = "Grouping_6",
)

ethnicity_codes_16 = codelist_from_csv(
  "codelists/opensafely-ethnicity-snomed-0removed.csv",
  column = "code",
  category_column = "Grouping_16",
)

language_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-preflang_cod.csv",
    column="code", )

carehome_codes = codelist_from_csv(
    "codelists/opensafely-nhs-england-care-homes-residential-status-ctv3.csv",
    column="code",)


##comorbidities
# Primary care

# smoking
clear_smoking_codes = codelist_from_csv(
  "codelists/opensafely-smoking-clear.csv",
  column = "CTV3Code",
  category_column = "Category",
)

unclear_smoking_codes = codelist_from_csv(
  "codelists/opensafely-smoking-unclear.csv",
  column = "CTV3Code",
  category_column = "Category",
)

# drinking
drinking_codelist = codelist_from_csv(
  "codelists/user-angel-wong-hazardous-drinking.csv",
  column = "code",
)

# illicit substances 
drug_usage_codelist = codelist_from_csv(
  "codelists/nhsd-primary-care-domain-refsets-illsub_cod.csv",
  column = "code",
)
drug_intervention_codelist = codelist_from_csv(
  "codelists/nhsd-primary-care-domain-refsets-illsubint_cod.csv",
  column = "code",
)
drug_assessment_declination_codelist = codelist_from_csv(
  "codelists/nhsd-primary-care-domain-refsets-illsubassdec_cod.csv",
  column = "code",
)

# diabetes
diabetes_codelist = codelist_from_csv(
  "codelists/primis-covid19-vacc-uptake-diab.csv",
  column = "code",
)

# diabetes resolved
diabetes_resolved_codelist = codelist_from_csv(
  "codelists/primis-covid19-vacc-uptake-dmres.csv",
  column = "code",
)

add diabetes complications

# BMI, WEIGHT, HEIGHT
    bmi_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-bmi.csv",
    column = "code",
    )

    # bmi
    bmi_value_codes = codelist_from_csv(
        "codelists/nhsd-primary-care-domain-refsets-bmival_cod.csv", 
        column="code")

    # height
    height_codes = codelist_from_csv(
        "codelists/opensafely-height-snomed.csv", 
        column="code")

    # weight
    weight_codes = codelist_from_csv(
        "codelists/opensafely-weight-snomed.csv", 
        column="code")


    # BMI stage
    bmi_stage_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-bmi_stage.csv",
    column = "code",
    )

    # severe obesity
    severe_obesity_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-sev_obesity.csv",
    column = "code",
    )

    # underweight
    bmi_underweight_status_codes = codelist_from_csv(
        "codelists/nhsd-primary-care-domain-refsets-bmiunder_cod.csv", 
        column="code")

    # underweight
    bmi_healthy_status_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-bmihealthy_cod.csv", column="code")

    # overweight
    bmi_overweight_status_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-bmiover_cod.csv", column="code")

    # all obese
    bmi_allobese_status_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-bmi30_cod.csv", column="code")

    # severely obese
    bmi_severelyobese_status_codes = codelist_from_csv("codelists/nhsd-primary-care-domain-refsets-lbmi40_cod.csv", column="code")


# CARDIOVASCULAR DISEASE
    # chronic heart disease
    chd_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-chd_cov.csv",
    column = "code",
    )

    # chronic kidney disease (no stage) 
    ckd_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-ckd_cov.csv",
    column = "code",
    )

    # heart failure
    heart_failure_codelist = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-hf_cod.csv",
    column = "code",
    )

    hf_codes = codelist_from_csv(
        "codelists/user-emilyherrett-heart-failure-ctv3.csv",
        column="code",)

    # coronary heart disease
    coronary_heart_disease_codelist = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-chd_cod.csv",
    column = "code",
    )

    mi_codes = codelist_from_csv(
        "codelists/opensafely-myocardial-infarction.csv",
        column="CTV3ID",)

    af_codes = codelist_from_csv(
        "codelists/opensafely-atrial-fibrillation-clinical-finding.csv",
        column="CTV3Code",)

stroke codes

# KIDNEY DISEASE
    # chronic kidney disease (all stages)
    ckd15_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-ckd15.csv",
    column = "code",
    )

    # chronic kidney disease (late stages)
    ckd35_codelist = codelist_from_csv(
    "codelists/primis-covid19-vacc-uptake-ckd35.csv",
    column = "code",
    )

    ckd_12_codes=codelist_from_csv(
        "codelists/nhsd-primary-care-domain-refsets-ckd1and2_cod.csv",
        column="code", )

    ckd_35_codes=codelist_from_csv(
        "codelists/nhsd-primary-care-domain-refsets-ckdatrisk2_cod.csv",  
        column="code", )

    ckd_45_codes=codelist_from_csv(
        "codelists/nhsd-primary-care-domain-refsets-ckdatrisk1_cod.csv",
        column="code", )

    creatinine_codes = codelist_from_csv(
        "codelists/user-bangzheng-creatinine-value.csv",
        column="code", )



# DIABETES CODES
    diabetes_codes = codelist_from_csv(
        "codelists/opensafely-diabetes.csv", 
        column="CTV3ID", )

    diabetes_t1_codes = codelist_from_csv(
        "codelists/opensafely-type-1-diabetes.csv", 
        column="CTV3ID", )

    diabetes_t2_codes = codelist_from_csv(
        "codelists/opensafely-type-2-diabetes.csv", 
        column="CTV3ID",)

    diabetes_unknown_codes = codelist_from_csv(
        "codelists/opensafely-diabetes-unknown-type.csv", 
        column="CTV3ID", )

# OTHER COMORBIDITIES
    dementia = codelist_from_csv(
        "codelists/opensafely-dementia-snomed.csv",
        column="id",)

    cancer_haemo = codelist_from_csv(
        "codelists/opensafely-haematological-cancer-snomed.csv",
        column="id",)

    cancer_lung = codelist_from_csv(
        "codelists/opensafely-lung-cancer-snomed.csv",
        column="id",)

    cancer_other = codelist_from_csv(
        "codelists/opensafely-cancer-excluding-lung-and-haematological-snomed.csv",
        column="id",)

    cancer_all = (
        cancer_haemo
        + cancer_lung
        + cancer_other
        )

    depression_codes = codelist_from_csv(
        "codelists/opensafely-depression.csv", 
        column="CTV3Code")

    osteoarthritis_codes = codelist_from_csv(
        "codelists/user-speed-vm-osteoarthritis-snomed-ct.csv",
        column = "code")

sleep_apnoea_codes = codelist_from_csv(
    "codelists/user-emilyherrett-sleep-apnoea.csv",
    column="code",)

falls_codes = codelist_from_csv(
    "codelists/opensafely-falls.csv",
    column="CTV3Code",)

clear_smoking_codes = codelist_from_csv(
    "codelists/opensafely-smoking-clear.csv",
    column="CTV3Code",
    category_column="Category",)

falls_codes_snomed = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-falls_cod.csv",
    column="code", )

hypertension_codes = codelist_from_csv(
    "codelists/opensafely-hypertension-snomed.csv",
    column="id", )


sbp_codes = codelist_from_csv(
    "codelists/opensafely-systolic-blood-pressure-qof.csv", 
    column="code")



Blood pressure (mm Hg) 
Hypertension
Total chol
HDL
LDL
triglycerides
non-HDl
total to HDL ratio (cholratio)
Dyslipidaemia
Familial hypercholesterolaemia
Family history of coronary heart disease 
Alcohol use
alcohol use disorder
Rheumatoid arthritis 
Cardiovascular risk score levels (0-10, 10-20, 20-30 and 30+%, using recorded QRISK2 or QRISK3 scores)
CVD risk score (any)
Recreational drug use
Bariatric surgery (using OPCS codes)
Housing insecurity and homelessness
Severe mental illness
Cognitive impairment
Learning disability + disability x 3
Menopausal status
Gastro-oesophageal reflux disease and acid reflux
Cardiovascular disease, by phenotype
Fasting glucose
Non-HCC cancer    

# ICD codes for hospitalisations and deaths
heart_failure_icd_codes = codelist_from_csv(
    "codelists/user-emilyherrett-heart-failure.csv",
    column="code",)

cvd_icd_codes = codelist_from_csv(
    "codelists/opensafely-cardiovascular-secondary-care.csv",
    column="icd",)



    # OPCS-4    
kidney_replacement_therapy_opcs_4_codes = codelist_from_csv(
    "codelists/user-viyaasan-kidney-replacement-therapy-opcs-4.csv",
    column="code",)


# Snomed codes for emergency care outcomes
# CVD
mace_emerg_codes = codelist_from_csv(
    "codelists/user-alwynkotze-mace-snomed.csv",
    column="code",)



# MEDICATION CODES
    betablocker_codes = codelist_from_csv(
        "codelists/opensafely-beta-blocker-medications.csv",
        column="id",)

    sglt2i_codes = codelist_from_csv(
        "codelists/user-john-tazare-sglt2-inhibitors-dmd.csv",
        column="code",)

    acei_codes = codelist_from_csv(
        "codelists/opensafely-ace-inhibitor-medications.csv",
        column="id",)

    arb_codes = codelist_from_csv(
        "codelists/opensafely-angiotensin-ii-receptor-blockers-arbs.csv",
        column="id",)

    diuretic_codes = codelist_from_csv(
        "codelists/pincer-diur.csv",
        column="id",)

    glp1_codes = codelist_from_csv(
    "codelists/opensafely-glp-1s-excluding-those-combined-insulin-dmd.csv",
    column="code",)

Statins
Antipsychotics
SGLT2is
amiodarone
tamoxifen
methotrexate


#FRAILTY CODES
add updated frailty codelists 

    fr_activity = codelist_from_csv(
        "codelists/user-gseghezzo-activity-limiation.csv",
        column="code",)

    fr_anaemia = codelist_from_csv(
        "codelists/user-gseghezzo-anaemia-and-haematinic-deficiency.csv",
        column="code",)

    fr_arthritis = codelist_from_csv(
        "codelists/user-gseghezzo-arthritis.csv",
        column="code",)

    fr_af = codelist_from_csv(
        "codelists/user-gseghezzo-atrial-fibrillation.csv",
        column="code",)

    fr_cerebro = codelist_from_csv(
        "codelists/user-gseghezzo-cerebrovascular-disease.csv",
        column="code",)

    fr_ckd = codelist_from_csv(
        "codelists/user-gseghezzo-chronic-kidney-disease.csv",
        column="code",)

    fr_diabetes = codelist_from_csv(
        "codelists/opensafely-diabetes-snomed.csv",
        column="id",)

    fr_dizzy = codelist_from_csv(
        "codelists/user-gseghezzo-dizziness.csv",
        column="code",)

    fr_dyspnoea = codelist_from_csv(
        "codelists/user-gseghezzo-dyspnoea.csv",
        column="code",)

    fr_falls = codelist_from_csv(
        "codelists/user-gseghezzo-falls.csv",
        column="code",)

    fr_foot_probs = codelist_from_csv(
        "codelists/user-gseghezzo-foot-problems.csv",
        column="code",)

    fr_fragility = codelist_from_csv(
        "codelists/user-gseghezzo-fragility-fracture.csv",
        column="code",) 

    fr_hearing = codelist_from_csv(
        "codelists/user-gseghezzo-hearing-impairment.csv",
        column="code",) 

    fr_hf = codelist_from_csv(
        "codelists/user-gseghezzo-heart-failure.csv",
        column="code",) 

    fr_heart_valve = codelist_from_csv(
        "codelists/user-gseghezzo-heart-valve-disease.csv",
        column="code",) 

    fr_housebound = codelist_from_csv(
        "codelists/user-gseghezzo-housebound.csv",
        column="code",) 

    fr_hypertension = codelist_from_csv(
        "codelists/user-gseghezzo-hypertension.csv",
        column="code",) 

    fr_hypertensionsyncope = codelist_from_csv(
        "codelists/user-gseghezzo-hypertensionsyncope.csv",
        column="code",) 

    fr_ihd = codelist_from_csv(
        "codelists/user-gseghezzo-ischaemic-heart-disease.csv",
        column="code",) 

    fr_memory = codelist_from_csv(
        "codelists/user-gseghezzo-memory-and-cognitive-problems.csv",
        column="code",) 

    fr_mobility = codelist_from_csv(
        "codelists/user-gseghezzo-mobility-and-transfer-problems.csv",
        column="code",) 

    fr_osteo = codelist_from_csv(
        "codelists/user-gseghezzo-osteoporosis.csv",
        column="code",) 

    fr_parkinsons = codelist_from_csv(
        "codelists/user-gseghezzo-parkinsonism-and-tremor.csv",
        column="code",) 

    fr_peptic_ulcer = codelist_from_csv(
        "codelists/user-gseghezzo-peptic-ulcer.csv",
        column="code",) 

    fr_pvd = codelist_from_csv(
        "codelists/user-gseghezzo-peripheral-vascular-disease.csv",
        column="code",) 

    fr_needs_care = codelist_from_csv(
        "codelists/user-gseghezzo-requirement-for-care.csv",
        column="code",) 

    fr_resp_disease = codelist_from_csv(
        "codelists/user-gseghezzo-respiratory-disease.csv",
        column="code",) 

    fr_skin_ulcer = codelist_from_csv(
        "codelists/user-gseghezzo-skin-ulcer.csv",
        column="code",) 

    fr_sleep = codelist_from_csv(
        "codelists/user-gseghezzo-sleep-disturbance.csv",
        column="code",)

    fr_social_vulnerability = codelist_from_csv(
        "codelists/user-gseghezzo-social-vulnerability.csv",
        column="code",)

    fr_thyroid = codelist_from_csv(
        "codelists/user-gseghezzo-thyroid-disease.csv",
        column="code",)

    fr_urinary_incontinence = codelist_from_csv(
        "codelists/user-gseghezzo-urinary-incontinence.csv",
        column="code",)

    fr_urinary_disease = codelist_from_csv(
        "codelists/user-gseghezzo-urinary-system-disease.csv",
        column="code",)

    fr_visual_impairment = codelist_from_csv(
        "codelists/user-gseghezzo-visual-impairment.csv",
        column="code",)

    fr_weight_loss = codelist_from_csv(
        "codelists/user-gseghezzo-weight-loss-and-anorexia.csv",
        column="code",)

    # FRAILTY LISTS - NUMERIC
    fr_barthel = codelist_from_csv(
        "codelists/user-gseghezzo-barthel-index.csv",
        column="code",)

    fr_haem1 = codelist_from_csv(
        "codelists/user-gseghezzo-haemoglobin-estimation-1.csv",
        column="code",)

    fr_haem2 = codelist_from_csv(
        "codelists/user-gseghezzo-haemoglobin-estimation-2.csv",
        column="code",)

    fr_af1 = codelist_from_csv(
        "codelists/user-gseghezzo-afib-numeric-1.csv",
        column="code",)

    fr_af2 = codelist_from_csv(
        "codelists/user-gseghezzo-afib-numeric-2.csv",
        column="code",)

    fr_af3 = codelist_from_csv(
        "codelists/user-gseghezzo-afib-numeric-3.csv",
        column="code",)

    fr_af4 = codelist_from_csv(
        "codelists/user-gseghezzo-afib-numeric-4.csv",
        column="code",)

    fr_af5 = codelist_from_csv(
        "codelists/user-gseghezzo-afib-numeric-5.csv",
        column="code",)

    fr_gfr = codelist_from_csv(
        "codelists/user-gseghezzo-glomerular-filtration-rate-ckd.csv",
        column="code",)

    fr_albumin = codelist_from_csv(
        "codelists/user-gseghezzo-urine-albumin-level-ckd.csv",
        column="code",)

    fr_urineacr = codelist_from_csv(
        "codelists/user-gseghezzo-urine-albumincreatinine-ratio-ckd.csv",
        column="code",)

    fr_urinema = codelist_from_csv(
        "codelists/user-gseghezzo-urine-microalbumin-level-ckd.csv",
        column="code",)

    fr_urine_protein = codelist_from_csv(
        "codelists/user-gseghezzo-urine-protein-level-ckd.csv",
        column="code",)

    fr_urine_totprotein = codelist_from_csv(
        "codelists/user-gseghezzo-urine-total-protein.csv",
        column="code",)

    fr_urine_pcindex = codelist_from_csv(
        "codelists/user-gseghezzo-urine-proteincreatinine-index-ckd.csv",
        column="code",)

    fr_urine_pcratio = codelist_from_csv(
        "codelists/user-gseghezzo-urine-proteincreatinine-ratio.csv",
        column="code",)

    fr_fallsnum = codelist_from_csv(
        "codelists/user-gseghezzo-falls-numeric.csv",
        column="code",)

    fr_dbp = codelist_from_csv(
        "codelists/user-gseghezzo-diastolic-hypertension-numeric.csv",
        column="code",)

    fr_sbp = codelist_from_csv(
        "codelists/user-gseghezzo-systolic-hypertension-numeric.csv",
        column="code",)

    fr_memorynum = codelist_from_csv(
        "codelists/user-gseghezzo-six-item-cog-test.csv",
        column="code",)

    fr_osteonum = codelist_from_csv(
        "codelists/user-gseghezzo-hip-dxa-tscore.csv",
        column="code",)

    fr_ap_index = codelist_from_csv(
        "codelists/user-gseghezzo-ankle-pressure-index.csv",
        column="code",)

    fr_resp_diseasenum = codelist_from_csv(
        "codelists/user-gseghezzo-copd-exacerbations-numeric.csv",
        column="code",)

    fr_tsh_level = codelist_from_csv(
        "codelists/user-gseghezzo-tsh-level.csv",
        column="code",)

    fr_serum_tsh_level = codelist_from_csv(
        "codelists/user-gseghezzo-serum-tsh-level.csv",
        column="code",)

    fr_weight_lossnum = codelist_from_csv(
        "codelists/user-gseghezzo-malnutrition-tool-score.csv",
        column="code",)

    drug_bnf_ch1_gi_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-1-gastro-intestinal-system-dmd.csv",
        column="code"
    )

    drug_bnf_ch2_cv_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-2-cardiovascular-system-dmd.csv",
        column="code"
    )

    drug_bnf_ch3_chest_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-3-respiratory-system-dmd.csv",
        column="code"
    )

    drug_bnf_ch4_cns_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-4-central-nervous-system-dmd.csv",
        column="code"
    )

    drug_bnf_ch5_inf_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-5-infections-dmd.csv",
        column="code"
    )

    drug_bnf_ch6_meta_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-6-endocrine-system-dmd.csv",
        column="code"
    )

    drug_bnf_ch7_gyn_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-7-obstetrics-gynaecology-and-urinary-tract-disorders-dmd.csv",
        column="code"
    )

    drug_bnf_ch8_cancer_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-8-malignant-disease-and-immunosuppression-dmd.csv",
        column="code"
    )

    drug_bnf_ch9_diet_blood_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-9-nutrition-and-blood-dmd.csv",
        column="code"
    )

    drug_bnf_ch10_muscle_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-10-musculoskeletal-and-joint-diseases-dmd.csv",
        column="code"
    )

    drug_bnf_ch11_eye_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-11-eye-dmd.csv",
        column="code"
    )

    drug_bnf_ch12_ent_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-12-ear-nose-and-oropharynx-dmd.csv",
        column="code"
    )

    drug_bnf_ch13_skin_dmd = codelist_from_csv(
        "codelists/user-kate-mansfield-bnf-13-skin-dmd.csv",
        column="code"
    )

    total_drugs_dmd = (
        drug_bnf_ch1_gi_dmd
        + drug_bnf_ch2_cv_dmd
        + drug_bnf_ch3_chest_dmd
        + drug_bnf_ch4_cns_dmd
        + drug_bnf_ch5_inf_dmd
        + drug_bnf_ch6_meta_dmd
        + drug_bnf_ch7_gyn_dmd
        + drug_bnf_ch8_cancer_dmd
        + drug_bnf_ch9_diet_blood_dmd
        + drug_bnf_ch10_muscle_dmd
        + drug_bnf_ch11_eye_dmd
        + drug_bnf_ch12_ent_dmd
        + drug_bnf_ch13_skin_dmd
    )