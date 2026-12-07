# ClaimCheck | CareBridge General Insurance

Fictional health insurer. Synthetic claims and historical awards are evidence for research.

Synthetic claims: 15,000 rows, 7,595 marked rejected (50.6%).
Leading reasons among rejected rows: PED waiting period 3,020 (39.8%), nondisclosure
1,712 (22.5%), incomplete documentation 1,020 (13.4%).
Ombudsman health repudiation subset: 164 awards, 74 allowed, 4 partly allowed,
34 dismissed, 52 outcome not extracted. Outcome labels are heuristic.
Denominators: 78 of 112 awards with an extracted outcome, or 78 of all 164.

## outcome=allowed

[Ombudsman awards, awards.csv line 6776] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6778] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6779] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6781] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6782] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6786] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6787] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6788] claim_type=health; is_repudiation=false; outcome=allowed

[Ombudsman awards, awards.csv line 6790] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6791] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6793] claim_type=health; is_repudiation=true; outcome=allowed

[Ombudsman awards, awards.csv line 6794] claim_type=health; is_repudiation=true; outcome=allowed

## outcome=dismissed

[Ombudsman awards, awards.csv line 6775] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6777] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6780] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6784] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6789] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6792] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6795] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6804] claim_type=health; is_repudiation=false; outcome=dismissed

[Ombudsman awards, awards.csv line 6813] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6816] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6827] claim_type=health; is_repudiation=true; outcome=dismissed

[Ombudsman awards, awards.csv line 6830] claim_type=health; is_repudiation=true; outcome=dismissed

## outcome=not extracted

[Ombudsman awards, awards.csv line 6768] claim_type=health; is_repudiation=true; outcome=not extracted

[Ombudsman awards, awards.csv line 6769] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6770] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6771] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6772] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6773] claim_type=health; is_repudiation=true; outcome=not extracted

[Ombudsman awards, awards.csv line 6774] claim_type=health; is_repudiation=true; outcome=not extracted

[Ombudsman awards, awards.csv line 6783] claim_type=health; is_repudiation=true; outcome=not extracted

[Ombudsman awards, awards.csv line 6785] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6798] claim_type=health; is_repudiation=false; outcome=not extracted

[Ombudsman awards, awards.csv line 6805] claim_type=health; is_repudiation=true; outcome=not extracted

[Ombudsman awards, awards.csv line 6806] claim_type=health; is_repudiation=true; outcome=not extracted

## outcome=partly allowed

[Ombudsman awards, awards.csv line 6796] claim_type=health; is_repudiation=true; outcome=partly allowed

[Ombudsman awards, awards.csv line 6829] claim_type=health; is_repudiation=true; outcome=partly allowed

[Ombudsman awards, awards.csv line 6985] claim_type=health; is_repudiation=true; outcome=partly allowed

[Ombudsman awards, awards.csv line 6987] claim_type=health; is_repudiation=true; outcome=partly allowed

## rejection_reason=AYUSH_Non_Accredited_Hospital

[Synthetic claims, dataset.csv line 72] diagnosis_category=General_Surgery; ped_type=Asthma; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 121] diagnosis_category=Kidney_Stones; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 304] diagnosis_category=Diabetes_Complications; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 467] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 470] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 508] diagnosis_category=Cardiac; ped_type=Asthma; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 606] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 642] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 735] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 880] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1102] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1267] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=AYUSH_Non_Accredited_Hospital; claim_settlement_type=Rejected

## rejection_reason=Exceeds_Reasonable_Customary_Rate

[Synthetic claims, dataset.csv line 155] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2578] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3252] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 4615] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 4775] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 5172] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 5863] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 13050] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 14109] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 14793] diagnosis_category=Mental_Health; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Exceeds_Reasonable_Customary_Rate; claim_settlement_type=Rejected

## rejection_reason=Fraud_Detected

[Synthetic claims, dataset.csv line 21] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 22] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 50] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 69] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 112] diagnosis_category=Cardiac; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 144] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 153] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 154] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 172] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 224] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 276] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 351] diagnosis_category=Orthopedic; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Fraud_Detected; claim_settlement_type=Rejected

## rejection_reason=Free_Look_Cancellation

[Synthetic claims, dataset.csv line 15] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 116] diagnosis_category=Maternity; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 140] diagnosis_category=Maternity; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 240] diagnosis_category=Orthopedic; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 297] diagnosis_category=Orthopedic; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 406] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 654] diagnosis_category=Hernia; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 780] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 838] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 923] diagnosis_category=Cancer; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 942] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1305] diagnosis_category=Orthopedic; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Free_Look_Cancellation; claim_settlement_type=Rejected

## rejection_reason=Incomplete_Documentation

[Synthetic claims, dataset.csv line 14] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 24] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 27] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 29] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 53] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 77] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 80] diagnosis_category=Diabetes_Complications; ped_type=Asthma; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 110] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 115] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 118] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 151] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 164] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Incomplete_Documentation; claim_settlement_type=Rejected

## rejection_reason=Late_Claim_Submission

[Synthetic claims, dataset.csv line 402] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 616] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 916] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 926] diagnosis_category=Cardiac; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1060] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1457] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1551] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1745] diagnosis_category=Orthopedic; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1988] diagnosis_category=Cardiac; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2429] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2461] diagnosis_category=General_Surgery; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3290] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Late_Claim_Submission; claim_settlement_type=Rejected

## rejection_reason=N/A

[Synthetic claims, dataset.csv line 2] diagnosis_category=Mental_Health; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 3] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 4] diagnosis_category=Maternity; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 13] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 16] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Full

[Synthetic claims, dataset.csv line 19] diagnosis_category=Cancer; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 20] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Full

[Synthetic claims, dataset.csv line 25] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 30] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Full

[Synthetic claims, dataset.csv line 31] diagnosis_category=Cataract; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 34] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

[Synthetic claims, dataset.csv line 35] diagnosis_category=Hernia; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Approved; rejection_reason=N/A; claim_settlement_type=Partial

## rejection_reason=Non_Disclosure_Of_Material_Fact

[Synthetic claims, dataset.csv line 7] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 11] diagnosis_category=Mental_Health; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 18] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 26] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 32] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 41] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 79] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 81] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 86] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 95] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 107] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 120] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Non_Disclosure_Of_Material_Fact; claim_settlement_type=Rejected

## rejection_reason=PED_Waiting_Period_Not_Served

[Synthetic claims, dataset.csv line 5] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 6] diagnosis_category=Diabetes_Complications; ped_type=Heart_Disease; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 8] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 10] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 12] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 17] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 23] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 28] diagnosis_category=Kidney_Stones; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 33] diagnosis_category=Kidney_Stones; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 38] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 39] diagnosis_category=Hernia; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 43] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=PED_Waiting_Period_Not_Served; claim_settlement_type=Rejected

## rejection_reason=Policy_Lapsed

[Synthetic claims, dataset.csv line 9] diagnosis_category=Cataract; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 64] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 78] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 83] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 101] diagnosis_category=Diabetes_Complications; ped_type=Diabetes; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 137] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 138] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 139] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 167] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 170] diagnosis_category=General_Surgery; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 189] diagnosis_category=Orthopedic; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 214] diagnosis_category=Maternity; ped_type=Asthma; ped_waiting_period_served=False; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Policy_Lapsed; claim_settlement_type=Rejected

## rejection_reason=Pre_Auth_Rejected

[Synthetic claims, dataset.csv line 134] diagnosis_category=Diabetes_Complications; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 261] diagnosis_category=Cancer; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 283] diagnosis_category=Hernia; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 352] diagnosis_category=Maternity; ped_type=Heart_Disease; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 375] diagnosis_category=Maternity; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 389] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 422] diagnosis_category=Hernia; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 618] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 745] diagnosis_category=Maternity; ped_type=Asthma; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 761] diagnosis_category=General_Surgery; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 836] diagnosis_category=Maternity; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 870] diagnosis_category=Orthopedic; ped_type=Asthma; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Pre_Auth_Rejected; claim_settlement_type=Rejected

## rejection_reason=Provider_Blacklisted

[Synthetic claims, dataset.csv line 165] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 556] diagnosis_category=Diabetes_Complications; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 941] diagnosis_category=Mental_Health; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 1676] diagnosis_category=Diabetes_Complications; ped_type=Hypertension_Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2096] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2591] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 2703] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3058] diagnosis_category=Cataract; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3593] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3622] diagnosis_category=Maternity; ped_type=Heart_Disease; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 3868] diagnosis_category=Cardiac; ped_type=Diabetes; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 4250] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Provider_Blacklisted; claim_settlement_type=Rejected

## rejection_reason=Sum_Insured_Exhausted

[Synthetic claims, dataset.csv line 2594] diagnosis_category=Mental_Health; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Non_Network; claim_status=Rejected; rejection_reason=Sum_Insured_Exhausted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 4476] diagnosis_category=Diabetes_Complications; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Sum_Insured_Exhausted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 5401] diagnosis_category=General_Surgery; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=False; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Sum_Insured_Exhausted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 10267] diagnosis_category=Orthopedic; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Sum_Insured_Exhausted; claim_settlement_type=Rejected

[Synthetic claims, dataset.csv line 12082] diagnosis_category=Cardiac; ped_type=Hypertension; ped_waiting_period_served=True; specific_disease_waiting_period_served=True; hospitalization_type=Network; claim_status=Rejected; rejection_reason=Sum_Insured_Exhausted; claim_settlement_type=Rejected
