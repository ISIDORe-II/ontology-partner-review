# Round 1 feedback: changes for Round 2

**Naming update (1 December 2026).** Following the ISIDORe II WP3 consultation, the working name RACO was replaced by [RAMO, the Resource Access Management Ontology](https://github.com/ISIDORe-II/ramo-ontology). The original consultation wording is retained below, apart from the updated name and the change in proposed prefix from `raco:` to `ramo:`.

18 forms from 8 organisations, plus feedback at the WP3 meeting. Joint reviews count as one form. Of the 18 forms, 13 did not give permission to publish identifiable answers. The summary below does not attribute comments to individuals.

**RAMO — Resource Access Management Ontology.** The access-management ontology developed in ISIDORe II describes the information infrastructures can record and exchange about requests for access, their evaluation, decisions and delivery. The proposed prefix is `ramo:`; the namespace IRI is not yet fixed. In the tables, `ramo:` names are working names for the review, not published IRIs. Reused terms keep their original prefixes.

**43 proposed changes from Round 1: 11 in EVORAO and 32 in RAMO.** Each row counts once; related fields are grouped.

## EVORAO — 11 changes

| ID | Target | Change for Round 2 |
| --- | --- | --- |
| E01 | `evorao:Bundle` | Make Bundle a direct subtype of `evorao:ProductOrService`, alongside Product and Service. A bundle can contain products, services or both. |
| E02 | `evorao:modelType` | Allow a broad biological category as well as the current specific organism description. |
| E03 | `evorao:Service` / model system | Describe the form of the model used. This describes what the service uses, not which category the service belongs to. |
| E04 | `evorao:Service` / model tissue or organ | Add an optional field for the tissue or organ represented. |
| E05 | `evorao:Term` / new subtype: Disease | Represent a disease by a reusable vocabulary term. |
| E06 | `evorao:Taxon` / associated disease | Record general disease associations once for the taxon, where known. |
| E07 | `evorao:PathogenIdentification` / associated disease | Record associations specific to this identification. Leaving the field empty is not a claim that no disease is associated. |
| E08 | `evorao:ProductOrService` / criterion assessment | Keep one overall `evorao:qualityGrading` for the offer. Where more detail is useful, record which criterion was assessed and the result for that offer (see R19). |
| E09 | `evorao:ProductOrService` / ordering channel | Link an offer to the receiving `ramo:AccessChannel` where supported; keep the existing access page for people. |
| E10 | `evorao:FundingSource` | Broaden the definition to cover full or partial support for a resource, activity or project. |
| E11 | `evorao:iri` | Clarify that this can be a web address or another global identifier for the resource. |

## RAMO — 32 changes

| ID | Target | Change for Round 2 |
| --- | --- | --- |
| R01 | `ramo:AccessRequest` / status | Record the status of the whole request. It need not be inferred from a decision or from the progress of one item. |
| R02 | `ramo:AccessRequest` / providers and subrequests | A request may have several subrequests, each with at most one parent. Reuse the same item references. Grouping by provider is possible, not compulsory. |
| R03 | `ramo:RequestRevision` | Keep earlier request and item states. Evaluations, access and funding decisions, and quotations can reference the exact version they concern. |
| R04 | `ramo:RequestedItem` / offer | Keep the offer IRI and the complete description as it stood when the request was submitted. Store a copy or link to that exact version. |
| R05 | `ramo:RequestedItem` / quantity | Record the number of units requested. What counts as one unit stays in the catalogue offer. |
| R06 | `ramo:RequestedItem`, `ramo:AccessProvision` / progress | Track separate aspects at the same time, e.g. delivery completed and invoiced by the provider. This does not require an Invoice record. |
| R07 | `ramo:AccessChannel` / channel type | Define Ordering API as a controlled value; Round 1 showed it as an example. |
| R08 | `ramo:AccessChannel` / exchange profile | Agree the common account and request fields. Let the receiving RI list additional required fields for the selected offers, return a request reference and expose its status. |
| R09 | `sioc:UserAccount` / status | Record whether a managed account is active or blocked. |
| R10 | `ramo:UserProfile` | Extend the account with optional profile fields and files. The account holder is still a Person, with their own organisational affiliations. |
| R11 | `ramo:UserProfile`, `ramo:AccessRequest`, `ramo:Agreement` / qualification document → `evorao:File` | Link to the same certificate file wherever needed. Identify the person or organisation it covers, not just the uploader. No separate certificate record is required. |
| R12 | `ramo:ProjectContext` / project lead | Identify the person responsible. The existing project description can cover objectives, planned work and expected results. |
| R13 | `ramo:ProjectContext` / intended use | Let the applicant select one or more intended uses from a vocabulary and add details in text. This describes the project, not its funding call. |
| R14 | `ramo:ProjectContext` / project funding | Reuse `evorao:FundingSource` for funding already supporting the applicant’s project. This does not mean the requested access is funded. |
| R15 | `ramo:ProjectContext` / related publication | Link by DOI to publications that give background for the project. Use R30 for publications resulting from the access. |
| R16 | `ramo:ProjectContext` / names and identifiers | Allow alternate names, including acronyms, and IRIs for the same project. |
| R17 | `ramo:Message` | Link a message to a request, an evaluation or both. It can include the author, recipients, date, text and files. |
| R18 | `ramo:AccessRequest`, `ramo:AccessEvaluation`, `ramo:Message`, `ramo:UserProfile` / attachment → `evorao:File` | Requests, evaluations, messages and user profiles can each have several attachments. The same file can be linked wherever it is needed. |
| R19 | `ramo:AccessEvaluation` / criterion assessment → `ramo:CriterionAssessment` | Record a criterion and its result without requiring a score. The overall evaluation conclusion stays separate. |
| R20 | `ramo:AccessRequest`, `ramo:RequestedItem` / funding | Keep the applicant’s request for funding, any preferred source and their preference if refused. Record the source selected by the RI separately; selection is not an award. |
| R21 | `ramo:Decision` / two proposed subtypes: `ramo:AccessDecision`, `ramo:FundingDecision` | Record access and funding outcomes separately for the request or items concerned. For example, access may be granted even if funding is refused. A decision can refer to the evaluations or earlier decisions that informed it. |
| R22 | `ramo:FundingDecision` / award | Record the funding source and amount awarded, including partial funding. If another organisation approved the funding, record its name and approval reference. |
| R23 | `ramo:RequestedItem` / amounts and currency | Estimated and final costs cover the whole line, including quantity, before funding. Keep the funded amount, amount payable and currency distinct; payable does not mean paid. |
| R24 | `ramo:CostComponent` | Record a charge such as shipping or accommodation once. It can cover the whole request, a single item, several items or a provision. |
| R25 | `frapo:Quotation`, `frapo:Invoice` (reuse candidates) / currency and billing | Record the currency and who is billed: the applicant or the infrastructure arranging access. The invoiced amount is not the funding awarded. The Invoice record stays optional. |
| R26 | `ramo:Agreement` | One material transfer agreement (MTA) or service agreement may cover the request, several items or provisions. A file can suffice. Where needed, identify the parties, objects outside the catalogue and version of the template used. |
| R27 | `ramo:AccessRequest`, `ramo:RequestedItem`, `ramo:AccessProvision` / proof of delivery → `evorao:File` | Link a delivery receipt or other proof to the request, requested item or provision it concerns. A separate provision record is optional. |
| R28 | `ramo:AccessProvision` / material concerned | Identify what was used, received, analysed or supplied when the offer does not identify it. |
| R29 | `ramo:AccessProvision` / delivered output → `ramo:Output` | A provision may have several outputs. Describe each result as delivered, with text, files or external references; the expected outcome belongs on the catalogue offer. |
| R30 | `ramo:AccessProvision` / resulting publication → `evorao:Doi` | Link by DOI to a publication arising from the work, separately from outputs delivered at the time. |
| R31 | `ramo:ProviderFeedback` | Record feedback from the facility separately from feedback from the user. Each infrastructure can use its own questions. |
| R32 | `sioc:UserAccount` / `sioc:Role` / `sioc:has_scope` | Only user accounts are assigned roles and receive the associated permissions. For example, an administrator can give a user permission to edit requests for one provider only. Belonging to that provider does not grant this permission. |

## Two clarifications from the Round 1 feedback

**The diagrams show how information is structured and can be exchanged, not how your infrastructure has to work.** An arrow connects records; it does not tell you what happens next. For example, the model can record who evaluated a request. Your infrastructure decides whether the applicant sees that name, how a decision is reached and what happens after it.

**An optional record is only needed when you use it.** For example, you can manage a request without recording an evaluation. If you do record one, some fields are required so that another infrastructure can understand it, including which request or items were evaluated.

If you reviewed Round 1, please check that the changes address your feedback and still fit the cases that already worked for you. If you did not take part, please join Round 2 so the model also supports your plans for future interoperability with other research infrastructures.
