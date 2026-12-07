# KB-03 CareBridge Rejection Reason Guide v1.0 (SYNTHETIC document, created for the ClaimCheck course project)

[KB-03 §1 How to use] Each reason code below matches the rejection_reason values in the synthetic claims dataset (KB-01). For each code: meaning, evidence the reviewer must check, and the common reason it is overturned. Counts come only from KB-01; this guide gives no counts.

[KB-03 §2 PED_Waiting_Period_Not_Served] Meaning: treatment relates to a pre-existing disease and the PED waiting period was not completed. Evidence: date of first diagnosis, policy inception and continuity, portability history, disclosure on proposal form. Overturn risk: waiting period credit from a ported policy was ignored, or the condition was not actually pre-existing. Regulatory cap: PED waiting period cannot exceed 36 months (KB-05 §2).

[KB-03 §3 Non_Disclosure_Of_Material_Fact] Meaning: insured did not disclose a material fact on the proposal. Evidence: proposal form answers, prior medical records showing diagnosis before inception. Overturn risk: the undisclosed condition is unrelated to the claim, or the policy is past the 60-month moratorium (KB-05 §2).

[KB-03 §4 Incomplete_Documentation] Meaning: mandatory documents (KB-02 §3) missing after query. Evidence: query log with dates. Overturn risk: insurer raised piecemeal queries or did not send a reminder before closing. Prefer a consolidated query before rejection.

[KB-03 §5 Late_Claim_Submission] Meaning: claim filed after the policy deadline. Evidence: discharge date vs intimation and submission dates. Overturn risk: delay was for genuine reasons; regulators expect such claims to be considered on merit.

[KB-03 §6 Policy_Lapsed and Free_Look_Cancellation] Policy_Lapsed: premium not paid within grace period, treatment date outside cover. Free_Look_Cancellation: policy cancelled within the free-look window, so no cover on treatment date. Evidence: premium receipts, cancellation request date.

[KB-03 §7 Sum_Insured_Exhausted and Exceeds_Reasonable_Customary_Rate] Sum_Insured_Exhausted: balance sum insured is zero for the policy year; partial payment up to balance is still due. Exceeds_Reasonable_Customary_Rate: billed amount above the reasonable and customary charge for the procedure in that city; only the excess is disallowed, not the whole claim.

[KB-03 §8 Pre_Auth_Rejected, Provider_Blacklisted, AYUSH_Non_Accredited_Hospital] Pre_Auth_Rejected: cashless request denied; insured can still file for reimbursement. Provider_Blacklisted: hospital on the insurer or industry blacklist; emergency admissions need separate review. AYUSH_Non_Accredited_Hospital: AYUSH treatment taken at a hospital without required accreditation.

[KB-03 §9 Fraud_Detected] Meaning: investigation found forged documents, inflated bills or a staged claim. Rule: ClaimCheck never labels any specific claim as fraud. Any fraud question about a live claim goes to the Special Investigation Unit (KB-04 §2).

[KB-03 §10 N/A] Rows with rejection_reason=N/A are claims that were not rejected (approved or settled).
