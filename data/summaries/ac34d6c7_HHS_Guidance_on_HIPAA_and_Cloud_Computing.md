---
id: ac34d6c7
resource_name: HHS Guidance on HIPAA and Cloud Computing
url: https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## A cloud service that holds PHI is a HIPAA business associate

The HHS Office for Civil Rights published this guidance in October 2016, with a set of FAQs. A cloud service provider (CSP) that creates, receives, maintains or transmits electronic protected health information (ePHI) for a covered entity or business associate is itself a business associate. The parties must sign a business associate agreement (BAA), and the CSP is directly liable under the HIPAA Rules. A CSP used by a business associate is a subcontractor business associate in turn.

Encryption does not change this. A CSP that stores only encrypted ePHI and holds no decryption key (a "no-view" service) is still a business associate. Encryption lowers the risk of unauthorized viewing but does not by itself meet the Security Rule's integrity and availability requirements, such as protection against malware and recovery after a disaster. Where the customer manages authentication itself, that can satisfy access control for both parties, but the CSP still has to protect its own administrative tools.

## The conduit exception covers transmission only

A provider cannot avoid business associate status by claiming to be a mere conduit, like the postal service. The exception covers transmission-only services, with storage only incidental to transmission. A CSP that maintains ePHI to store it is a business associate even if it never views the data.

## Other answers in the FAQs

- **Risk analysis**: the customer must understand what the CSP does with ePHI to do its own risk analysis. Service level agreements are the place to set out each party's responsibilities.
- **Incidents and breaches**: the CSP documents security incidents and meets the breach notification rules like any other business associate.
- **Offshore storage**: ePHI may be stored on servers outside the United States, but the risk analysis should weigh the added risk, and other laws may apply.
- **After the contract**: HIPAA does not require the CSP to keep ePHI once its services end.
- **Audits**: HIPAA does not require a CSP to give customers its security documentation or let them audit it. That has to be negotiated.
- **Mobile devices**: ePHI in the cloud may be reached from mobile devices with appropriate safeguards.
- **De-identified data**: a CSP that receives only data de-identified under the Privacy Rule is not a business associate.

The guidance does not address APIs or distinguish between kinds of cloud service.

## Why this is in scope

It is the United States federal rule behind the "Data containing PHI" row of Model Routing and Data Retention, which requires a business associate agreement where one applies. The guidance was published in 2016 and does not mention AI services.
