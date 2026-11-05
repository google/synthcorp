**Head of Data & Analytics:** Thanks for jumping on, everyone. We have forty-five minutes to finalize the Business Glossary Version 2 definitions and resolve the lingering semantic issues from the Bean Barn acquisition. Specifically, we need to sign off on three core items: the Bean Barn POS transaction status code mapping into our canonical data model, the tax-inclusive gross-to-net calculation for Bean Barn registers, and the store-level Legacy Comp Ratio. If we align today, the data platform team will tag Glossary v2 and push the pipeline transformation changes to production this sprint.

**Bean Barn Integration Lead:** Let's jump straight to the POS ticket status codes. As detailed in the integration spec, legacy Bean Barn registers dump raw, single-character transactional statuses: `S`, `V`, `C`, and `T`. We need to harmonize these into our enterprise ERP standard. My team proposes mapping `S` to `ZREL` for settled, revenue-generating tickets; `V` to `ZVOID` for transactional line-item or basket cancellations; and `C` to `ZCOMP` for promotional or managerial zero-out comps. The sticking point is `T`. Historically, managers used `T` for both active register training and offline unmigrated diagnostic batches. 

**VP of Finance:** From an audit and revenue recognition perspective, `T` status transactions cannot touch top-line numbers under any circumstances. If an unmigrated or training ticket leaks into reporting, we risk overstating order volume and skewing average ticket size. `S` to `ZREL`, `V` to `ZVOID`, and `C` to `ZCOMP` make complete sense, but `T` records must be tagged as training/unmigrated and explicitly isolated in the staging schema. They should never flow into our downstream `fct_sales_transactions` table.

**Retail Operations Director:** I agree on isolating `T`, but we cannot ignore them entirely in telemetry. Operations needs to monitor which acquired stores are running high training tickets so we can evaluate cashier onboarding velocity. As long as `T` is flagged appropriately in the data mart and filtered out of revenue metrics, we satisfy operations without corrupting Finance’s books. What I am more worried about is the gross-to-net math. Bean Barn stores have historically operated under a tax-inclusive menu model, whereas our core brand runs a tax-exclusive model. If we compare the raw ticket totals, my district managers will look like their sales dropped once we back out the tax.

**VP of Finance:** That brings us to our second agenda item. In legacy Bean Barn stores, a $10.00 register ticket includes municipal and state tax. Our core legacy registers show a $10.00 subtotal plus tax at checkout. To standardize `Chain Net Sales` across both brands in Business Glossary v2, we must strip out the embedded 7.25% blended tax rate from Bean Barn receipts. The calculation cannot be a flat deduction of raw sales; it must mathematically extract the tax base. The definition for Bean Barn Net Sales in the semantic layer must be: `(Gross_Receipt_Amount - Discounts) / (1 + 0.0725)`. 

**Head of Data & Analytics:** That formula is clean and deterministic, but let’s be precise about sequence of operations in dbt. We should calculate `Tax_Excluded_Gross = Gross_Receipt_Amount / 1.0725`, then subtract discounts if discounts were applied pre-tax, or compute net on the post-discount balance. Based on Bean Barn's ticket ledger, discounts are applied before the tax is calculated on the receipt. Therefore, the formula `(Gross_Receipt_Amount - Line_Discounts) / 1.0725` accurately represents the true net taxable revenue. We will persist `Tax_Excluded_Gross_Amount`, `Calculated_Tax_Amount`, and `Net_Sales_Amount` as separate physical columns in `fct_sales_transactions` to maintain GAAP audit trails.

**Retail Operations Director:** That resolves the accounting side, but it creates a reporting variance for my store managers looking at historical year-over-year comps. If a Bean Barn store did $100,000 tax-inclusive last year, and we report $93,240 net this year, the store looks like it’s down nearly 7% when unit velocity might actually be flat or positive. This is why we need to adopt the "Legacy Comp Ratio" metric in Business Glossary v2. 

**Bean Barn Integration Lead:** Exactly. The Legacy Comp Ratio recalculates historical pre-acquisition Bean Barn store performance using the same 7.25% de-tax formula before generating the comparable store growth percentage. Without this synthetic baseline, year-over-year comp sales will be mathematically distorted for the next twelve months until we lap the acquisition date.

**Head of Data & Analytics:** We already have a draft definition for `Legacy_Comp_Ratio` in the Glossary v2 draft: it defines the metric as `Current Period Net Sales / Re-baselined Prior Period Net Sales`, where Prior Period Net Sales for legacy stores applies the reverse tax extraction formula to historical periods. If we adopt this, operations and finance share the exact same denominator when discussing same-store sales growth.

**VP of Finance:** Finance approves that definition. It ensures parity. However, we must explicitly state in the Business Glossary that `Legacy_Comp_Ratio` is an operational performance metric, not a statutory GAAP metric. External investor relations and audit packages will reference standard `Comp Store Sales`, which will reflect the re-baselined historical figures uniformly. 

**Retail Operations Director:** That works for Operations. My district managers get an apples-to-apples performance baseline, and register cashiers won't be penalized by tax modeling changes. 

**Bean Barn Integration Lead:** To confirm the database conventions for ingestion: in the ELT pipeline, `stg_bean_barn__pos_tickets` will map `ticket_status`:
- `'S'` -> `'ZREL'` (Settled / Recognized Revenue)
- `'V'` -> `'ZVOID'` (Voided)
- `'C'` -> `'ZCOMP'` (Comped / Non-revenue offset)
- `'T'` -> `'ZTRAIN'` (Training / Unmigrated; excluded from all analytical marts via model filtering where `ticket_status != 'ZTRAIN'`).

**Head of Data & Analytics:** Perfect. We will embed the 7.25% inclusive-tax adjustment logic directly into our central transformation layer, implement the `Legacy_Comp_Ratio` metric logic within our semantic layer, and lock down the status mappings as discussed. I will compile these four pillars into Business Glossary v2 and distribute it for formal sign-off.

**VP of Finance:** Finance signs off.

**Retail Operations Director:** Operations signs off.

**Bean Barn Integration Lead:** Integration team is ready to deploy.

[Decision]: Approve and publish Business Glossary Version 2, implementing Bean Barn POS status mappings as S->ZREL, V->ZVOID, C->ZCOMP, and isolating T->ZTRAIN from revenue models; standardize Chain Net Sales for Bean Barn stores by applying the formula '(Gross_Receipt_Amount - Line_Discounts) / 1.0725'; and formally establish the Legacy Comp Ratio metric to re-baseline historical performance against tax-exclusive revenue.