# What Is COT? Fabless Companies and Responsibilities Across the COT and ASIC Design Flows

> **One-sentence summary**: COT means the customer retains full control over the chip's technical definition, design data, and supply chain sovereignty, and directly places an order with a foundry. In the ASIC model, the entire design and delivery of a custom chip are entrusted to an external ASIC company. The difference between the two lies not in "who writes RTL," but in "who bears the ultimate responsibility for GDS, masks, yield, and delivery."

> **Version**: v1.1 (Added Chapter 11: EDA Task-Level Breakdown)  
> **Date**: 2026-10-21  
> **Target Audience**: Management, product/architecture/research and development/supply chain/business personnel at chip/system companies, as well as investors, consultants, and policy researchers  
> **Keywords**: Fabless, COT, ASIC, Turnkey, design services, full chip process, industry division of labor, organizational functions

## Table of Contents

0. Reading Guide and Key Takeaways
1. Concepts and Boundaries: Fabless, COT, ASIC
2. Different Types of Fabless Companies
3. Full Process Overview: From Architecture Definition to Delivery
4. Stage-by-Stage Breakdown: Who Does What When
5. Industry Role Map: What Each Company is Responsible For
6. Internal Departmental Structure: Division of Responsibilities from Marketing to RMA
7. Business and Contracts: How Control Translates into Clauses
8. How to Choose: COT, ASIC, or Hybrid
9. Risks and Controls
10. Typical Scenarios
11. Frontend and Backend EDA Full Process: Task-Level Breakdown
12. Glossary
Appendix A: Full Process Deliverables List
Appendix B: Mode Selection Scoring Template
Appendix C: References

## 0. Reading Guide and Key Conclusions

### 0.1 One-Sentence Definition

- **COT (Customer Owned Technology, Customer Owned Technology)**: The customer owns the technical definition, design database, and supply chain decision-making rights for the chip. The customer (or an organization engaged with a design service provider) completes the design from architecture to GDS, directly signs a tape-out/wafer contract with a foundry, and typically directly manages packaging and test, IP, EDA, and other suppliers. The customer is the overall integrator and bears the ultimate responsibility for design functionality, yield, cost, and delivery.
- **ASIC Mode (as defined in this document)**: The customer entrusts the specific requirements for a custom chip (sometimes only system-level specifications, sometimes down to architecture or netlist) to an external ASIC company/design service company. The latter assumes the primary responsibility for architecture, design, verification, back-end, tape-out, packaging and test, and mass production delivery. The customer pays for NRE plus per-unit price (sometimes plus royalty) and receives a usable chip/module, typically without direct ownership of GDS or wafer contracts.
- **Fabless**: A company that does not own a foundry but engages in chip definition, design, and sales. COT and ASIC are two **delivery models** of Fabless, not two types of chips.

### 0.2 Ten Key Conclusions

1. **The boundary between COT/ASIC is the responsibility boundary, not a measure of technical superiority.** COT does not equate to advanced technology, and ASIC does not equate to being outdated; a 3nm AI chip can either follow COT or ASIC turnkey.
2. **COT customers are the overall integrators, and ASIC companies are the general contractors.** The former bears the final responsibility for the design, budget, schedule, and acceptance; the latter delivers a "usable chip" according to the contract.
3. **Fabless is a "manufacturing model," and COT/ASIC is a "delivery model," and they are not on the same dimension.** Fabless answers the question of "whether to build a factory themselves," while COT/ASIC answers the question of "who does the design and who is responsible for GDS and delivery." A product-oriented Fabless company can choose either COT or ASIC turnkey; an ASIC company is typically also a Fabless company.
4. **The core assets of COT are architecture, GDS, and supply chain relationships; the core assets of an ASIC company are IP, process, project portfolio, and customer trust.**
5. **Control and risk must be transferred together.** To gain control over COT, one must bear the corresponding fixed costs, team building, and risk of failure; transferring the risk to an ASIC company usually results in it being priced into NRE or unit price.
6. **In comparison, COT places more cost on fixed investment with lower marginal cost; ASIC places more cost on NRE and per-chip price.** Volume is the dividing line, but not the only factor; team capability, differentiation, and supply chain security are equally important.
7. **Hybrid models are the norm.** Pure COT and pure turnkey are at the two ends of the spectrum, with a large number of combinations in between, such as "the customer does the architecture/frontend, and the partner does the backend/manufacturing."
8. **Organizational capability determines the boundary.** Without backend, Foundry engineering, packaging and testing, and supply chain capabilities, COT can easily become "signing the contract oneself, but being unable to control the supplier."
9. **The two core elements of the contract are ownership of GDS/mask and ownership of IP prospect.** These two determine exit cost, second-source capability, and long-term bargaining power.
10. **Stage gates are more important than final acceptance.** The success or failure of a chip project is often decided at key milestones such as specification freeze, architecture review, RTL freeze, and tapeout review, rather than being discovered only during final testing.

### 0.3 Reading Path

- **Just Establishing Concepts**: Chapters 1, 2 + Chapter 12 Glossary.
- **Need to Do Technology Selection**: Chapters 1, 3, 7, 8.
- **Need to Build Organization/Team**: Chapters 4, 6, 9.
- **Need to Review EDA Task-Level Flow**: Chapter 11.
- **Need to Review Industry Division and Business Terms**: Chapters 5, 7.
- **Need to Do Investment/Consulting/Policy Research**: Chapters 2, 5, 8, 10.

## 1. Concepts and Boundaries: Fabless, COT, ASIC

### 1.1 Position of Fabless in the Supply Chain

The chip supply chain can be roughly divided into four segments: "Design—Manufacturing—Packaging and Test—System." Fabless is located in the design segment, responsible for chip definition, architecture, RTL, verification, backend, and productization; it does not own a foundry and outsources manufacturing to a Foundry, and packaging and test to an OSAT. The counterpart of Fabless is IDM (Integrated Device Manufacturer, design + manufacturing + packaging and test integration), and between the two is Fab-lite (retaining some manufacturing/packaging and test capabilities, with advanced nodes outsourced).

| Mode | Chip Design | Wafer Manufacturing | Packaging and Test | Typical Representatives (Examples) |
|---|---|---|---|---|
| IDM | Own | Own | Own/Partially Outsourced | Intel, TI, Infineon, Samsung (partial) |
| Fab-lite | Own | Partially Own + Partially Outsourced | Own/Outsourced | ST, NXP, Infineon (some product lines/transformation) |
| Fabless | Own | Outsourced | Outsourced | Qualcomm, NVIDIA, MediaTek, HiSilicon |
| Foundry | No customer design | Own | No | TSMC, UMC, SMIC, GlobalFoundries |
| OSAT | No | No | Own | ASE, Amkor, JCET, TFME |
| Chipless/IP | Own IP | No | No | Arm, Imagination, Rambus |

> **Note**: In reality, the boundaries are blurred. An IDM may outsource advanced nodes; a Foundry provides PDK, IP ecosystem, and design service partners, but does not take responsibility for the customer's design functionality; an OSAT may also provide packaging design services. The classification in the table is the "main mode," not an absolute identity.

The core of Fabless is not simply "no factory," but rather **externalizing the capital-intensive manufacturing process and keeping design, product definition, and customer relationships within the company.** This also explains why the business model of Fabless highly depends on product definition, IP reuse, design efficiency, and supply chain management.

### 1.2 COT: Customer Owned Technology

> **The essence of COT is not "doing everything yourself," but rather "making all key decisions yourself and taking ultimate responsibility for the outcome."**

COT is expanded in different literature as: **Customer Owned Technology** (Customer Owned Technology, which this article adopts) and **Customer Owned Tooling** (Customer Owned Tooling, commonly used in early literature). Both describe the same boundary of responsibility: the customer owns the design database and has the authority to select the process, and directly places an order with the foundry. The classic early definition is "the customer designs up to GDSII, directly sends it to the foundry for manufacturing, and then outsources packaging and testing themselves," and it points out that COT and ASIC are the two extremes of the Fabless outsourcing model (EE Times, 2002; [Design & Reuse reprint](https://www.design-reuse.com/article/57453-asic-to-cot-knowing-your-outsourcing-options/)).

The "ownership" in COT is reflected in three levels:

| Ownership | Meaning | Typical Evidence |
|---|---|---|
| Technology Definition Authority | Product specifications, architecture, IP selection, and process selection are decided by the customer | The customer leads the architecture review and sign-off on the spec |
| Design Data Ownership | RTL, netlist, GDS, and mask data are owned or controlled by the customer | The customer holds the GDS and decides the tape-out |
| Supply Chain Control Authority | Foundry, OSAT, capacity, and inventory are directly managed by the customer | The customer directly signs the wafer/packaging and testing contract |

#### What the Foundry Does and Does Not Do in COT

**Does**:

- Provides PDK, design rules, tech file, SPICE model, corner model.
- Provides or through ecosystem partners provides standard cell library, IO library, Memory Compiler, analog IP.
- Provides DRC/LVS/ANT/DFM check decks.
- Maintains a directory of IP partners and design service providers.
- Provides or coordinates mask manufacturing, provides wafer manufacturing, WAT/PCM testing, and yield learning.
- Conducts tape-out review, checks manufacturability (not functional correctness).

**Does Not Do**:

- Not responsible for the design functionality, performance, or PPA of the customer's design.
- Does not own the customer's GDS/IP.
- Not responsible for the customer's inventory, sales, and product responsibility.
- Does not perform system definition, software definition, or product roadmap for the customer.
- Does not guarantee "product yield"; only responsible for manufacturing quality according to wafer acceptance standards.

#### What Can Be Outsourced in COT

COT customers can extensively outsource front-end design, verification, back-end, DFT, packaging design, test development, logistics, and FAE. However, the following responsibilities **cannot be outsourced**:

- Final decision on architecture and specifications.
- Final signoff of GDS/mask.
- Selection and contract of Foundry/OSAT.
- Final responsibility for product yield, cost, and delivery.
- Customer interface and product responsibility.

An analogy from the construction industry: COT customers are both the owner and the lead integrator, who can hire design institutes, hire supervisors, and subcontract construction to general or subcontractors. However, they still bear responsibility for the drawings, budget, schedule, and acceptance. COT customers may not be familiar with a specific back-end process, but they must own the GDS, select the right supplier, sign the correct contract, and bear the consequences of tape-out failure.

#### Cost Structure of COT

- **Fixed Costs**: Team, EDA license, IP licensing, mask, test/packaging development, prototype tape-out.
- **Variable Costs**: Wafer, packaging, testing, yield loss, logistics, inventory.
- **Economies of Scale**: The higher the production volume, the thinner the fixed cost per unit, and the more pronounced the marginal cost advantage of COT.
- **Main Risks**: Architecture errors, respin, yield ramp-up, capacity allocation, inventory.

### 1.3 ASIC Model: Non-COT Commissioned Design and Delivery

> **The essence of the ASIC model is "outsourcing the overall responsibility of chip design delivery to a general contractor." The customer buys "a usable chip + controllable NRE/unit price," rather than "their own design database."**

"ASIC" originally refers to a product category (Application-Specific Integrated Circuit, Application-Specific Integrated Circuit). In this article, it is used as a **business model label**, specifically referring to the mode where a **custom chip delivery is handled by an external ASIC company**, i.e., **non-COT**. It is a spectrum that includes variants such as full turnkey, design-only, and back-end-only.

| Variant | Customer Provided | ASIC Company Responsibility | GDS Ownership | Typical Scenario |
|---|---|---|---|---|
| Full turnkey | Requirements/Specifications | Architecture + Design + Backend + Tape-out + Packaging & Test + Mass Production | ASIC Company | No design team, low volume, fast time-to-market |
| Design-only | Requirements/Specifications | Design to GDS | Customer | Customer has manufacturing/testing capabilities |
| Backend-only | Netlist/RTL | DFT + Backend + Tape-out | Customer or joint | Customer has frontend capabilities |
| Front-end-only | Requirements/Specifications | Architecture + RTL + Verification | Customer | Customer has backend capabilities |
| Hybrid (adjacent model): COT + design service | Architecture/Frontend | Backend/DFT/Verification/Physical Implementation | Customer | Want to retain control but lack team resources |

> The GDS ownership in the table is a common arrangement; actual ownership is determined by contract. Full turnkey may also specify that the customer owns the GDS; design-only may also specify that the ASIC company retains background IP.

#### What ASIC Companies Typically Have

- **Architecture and Platform Capabilities**: Reference architecture, IP portfolio, performance models, PPA evaluation.
- **Design Implementation Capabilities**: Front-end, verification, backend, DFT, packaging/test engineering.
- **Supply Chain Relationships**: Foundry, OSAT, substrate, test facility capacity and pricing.
- **Project and Quality Management**: Multi-project parallelism, milestones, quality systems, customer audits.
- **Information Security**: Customer IP isolation, access control, NDA, data not landing.

#### The Customer's Role in the ASIC Model

- Define requirements, confirm specifications, approve architecture and milestones.
- Provide proprietary IP, software, system knowledge, test scenarios.
- Pay NRE, and accept according to the contract.
- Typically do not directly interact with GDS, Foundry, OSAT; have limited visibility into WIP and supply chain.
- May have audit rights, quality agreements, escrow, and second-source rights.

#### ASIC Business Structure

- **NRE** covers architecture, design, verification, back-end implementation, IP, masks, prototypes, and test and package development. Customers usually pay against milestones.
- **Unit price** covers wafers, packaging, test, yield loss, logistics, warranty, and the ASIC provider’s gross margin.
- **Royalties** are used on some IP-intensive or long-lived projects.
- **Minimum volumes and rolling forecasts** help the ASIC provider reserve capacity and recover its investment.
- **Annual price reductions** are common in volume-production agreements.

### 1.4 Delivery models form a spectrum

Pure COT and full turnkey are the endpoints. Most projects fall somewhere between them. To classify a project, ask who has final responsibility for GDS and the supply chain. RTL authorship alone does not answer that question.

| Model | Customer responsibilities | Partner responsibilities | GDS/masks | Foundry contract | Typical application |
|---|---|---|---|---|---|
| Pure COT | Architecture, front end, back end, DFT, tape-out, packaging and test, supply chain | IP, EDA, optional overflow capacity | Customer | Customer | High volume, differentiated product, full team |
| COT with design services | Architecture, front end, product, supply chain | Back end, DFT, verification, physical implementation, some front-end work | Customer | Customer | Team wants control but needs extra capabilities |
| Hybrid | Architecture and front end | Back end, tape-out, packaging and test, volume production | Customer or shared | Customer or partner | Medium volume, tight schedule |
| Full turnkey | Requirements, specification, acceptance | Entire flow | ASIC provider | ASIC provider | Limited team, low volume, short time to market |
| Design only | Requirements and manufacturing | Design through GDS | Customer | Customer | Customer has manufacturing capabilities |
| Back end only | Front end and netlist | DFT, back end, tape-out | Customer or shared | Customer | Customer has front-end expertise and needs back-end support |

> These are typical arrangements. A contract can assign GDS ownership to the customer and the foundry contract to the ASIC provider.

**Key Point**: Writing "who is responsible" in the contract does not equal "who executes". COT customers can outsource execution but retain decision rights and ultimate responsibility; ASIC customers can also outsource execution, but typically transfer some decision rights to the ASIC company. **Responsibility, control, and risk must align.**

### 1.5 Six Common Misconceptions

1. **"COT means building your own wafer fab."** Wrong. Building your own fab is an IDM; COT still outsources wafer manufacturing to a Foundry.
2. **"COT means doing everything yourself."** Wrong. COT can heavily outsource, but the key is that the customer owns the technology definition, GDS, and supply chain decision rights.
3. **"ASIC means low-end and outdated."** Wrong. Many advanced AI chips, networking chips, and automotive chips are delivered by ASIC companies; ASIC is a delivery model, not a process node level.
4. **"Having GDS means owning IP."** Wrong. GDS is layout data, while IP refers to licensing rights; the copyright, patents, and re-licensing rights of IP are typically held by the IP provider.
5. **"COT is always cheaper than ASIC."** Wrong. COT has high upfront fixed costs, and when production volume is low, team is incomplete, and yield ramp is slow, it may be more expensive than ASIC.
6. **"Fabless is the same as COT."** Wrong. Fabless means "not doing manufacturing," while COT means "customer owns design and supply chain sovereignty"; Fabless companies can also choose ASIC turnkey.

## 2. Types of Fabless Companies

### 2.1 Clarifying Six Terms

"Fabless company" is not a homogeneous group. To determine the type of a company, at least three questions should be asked: **Who defines the product? Who owns the design database? Who is responsible for manufacturing and delivery?**

| Term | Emphasis | Points Often Confused |
|---|---|---|
| Fabless | Does not own a foundry | Not equal to not doing packaging and testing, not equal to having no design services |
| Design house | Design services/design company | Can be a Fabless or a Fab-lite; can do products or services |
| ASIC house | Custom chip delivery | Not equal to only doing ASIC products; many also do IP and platforms |
| COT | Customer owns technology/data/supply chain sovereignty | Not a type of company, but a delivery model |
| Chipless | Sells IP, not chips | Not traditional Fabless, but belongs to the design ecosystem |
| IDM | Integrated design, manufacturing, and packaging/test | Opposite of Fabless, but may partially outsource |

> Strictly speaking, **COT is not a type of company**, but a delivery model. In the industry, it is common to refer to "companies that follow the COT model" as "COT customers," but do not place it on the same classification level as "product-oriented Fabless" or "ASIC company."

### 2.2 Six Types of Fabless

| Type | Definition | Revenue Source | Design Sovereignty | Typical Model | Representative (Examples) |
|---|---|---|---|---|---|
| Product Fabless | Define their own products, own brand and channels, sell chips to multiple customers or specific large customers | Chip sales | Own (COT) or partner (turnkey) | COT as main, hybrid | Qualcomm, MediaTek, NVIDIA, AMD, HiSilicon, Great Wall, Weir |
| Service Fabless / ASIC House | Custom design according to customer needs, without owning end product brand | NRE + per-unit gross margin of mass production + possible royalty | ASIC company or customer (contract) | Act on behalf of customer to interface with Foundry/OSAT | Alchip, GUC, Faraday, VeriSilicon, Socionext, Broadcom Custom Silicon, Marvell Custom |
| System In-House Fabless | Chip team within system company/CSP/automotive OEM, chips mainly for internal use | System/service revenue, chips not sold separately | System company itself | COT + design service | Apple, Google, Amazon, Microsoft, Meta, Tesla |
| IP Fabless / Chipless | Do not sell chips, sell IP licensing and royalty | License + Royalty | IP roadmap | No wafer manufacturing | Arm, Imagination, Alphawave, Rambus, VeriSilicon IP |
| Fab-lite (Contrast Type) | Retain some wafer/fabrication and packaging/test capabilities, advanced nodes outsourced | Chip sales | Own | Partially own + partially outsourced | ST, NXP, Infineon (some product lines/transformation form) |
| Startup Fabless | Small team, limited cash flow, tight time to market for chip startups | Financing + chip sales/NRE | Own or service provider | COT-lite / turnkey | Startups in various fields |

#### 2.2.1 Product Fabless

These companies define their own products and own their brands and sales channels. They sell chips to multiple merchant-market customers or to a particular large customer. Chip sales generate revenue. Their strengths lie in product definition, architecture, the software ecosystem, and distribution. Large firms typically use COT, while small and midsize firms often use a hybrid model. This category comes closest to what people generally mean by a “chip company.”

**Key Features**:

- Product roadmap-driven, rather than single customer project-driven.
- Requires continuous investment in brand, channel, FAE, and software ecosystem.
- Large companies typically build their own backend/Foundry engineering teams, directly managing packaging and test and supply chain, following COT.
- Medium and small companies may outsource backend/production, following hybrid or turnkey models.

#### 2.2.2 Service-oriented Fabless / ASIC House

Does not own a terminal product brand, and performs custom design according to customer needs. Revenue comes from NRE, per-unit gross margin from mass production, and sometimes royalty. Core capabilities include architecture consulting, IP reuse, design implementation, project management, Foundry/OSAT relationships, and production operations.

**Key Features**:

- Multiple projects in parallel, with project management and customer interface being extremely important.
- Requires platformized IP and reusable processes, otherwise each project starts from scratch.
- Customer IP isolation and information security are the lifeline.
- Revenue is affected by customer project progress, tape-out success rate, and production ramp-up.
- The scale and relationship with Foundry/OSAT are part of competitiveness.

#### 2.2.3 System Self-Research Fabless

Chip teams within system companies/CSPs/automotive OEMs, chips are not sold externally (or mainly used internally), aiming for differentiation, TCO, and supply security. Core capabilities include system architecture, software, workload understanding, and soft-hard synergy. Typically follows COT or COT + design service.

**Key Features**:

- Chips are part of the system's competitiveness, and "chip gross margin" is not calculated separately.
- Strong software/system teams, and the organizational structure of the chip team varies by company.
- High requirements for supply chain security, long-term supply, and customization.
- May not have merchant sales/channel departments.
- Commonly use "COT + design service" to quickly supplement backend/DFT/packaging and test capabilities.

#### 2.2.4 IP-type Fabless / Chipless

Does not sell chips, sells IP licensing and royalty. Core capabilities include IP productization, verification, documentation, support, and ecosystem. IP companies are upstream of COT and ASIC models.

**Key Features**:

- Revenue is license + royalty, with high gross margin, but R&D investment is upfront.
- The product is "integrable IP", not "deliverable chip".
- Requires strong documentation, QA, compatibility testing, and customer support.
- Forms an ecosystem alliance with EDA, Foundry, and ASIC provider.
- Advanced interface IP (PCIe, CXL, HBM, SerDes, UCIe) is becoming increasingly critical.

#### 2.2.5 Fab-lite (Contrast Type)

Retains some wafer/fabrication and packaging & test capabilities, outsourcing advanced nodes; it is between IDM and Fabless. It is not pure Fabless, but is often used as a contrast when discussing "Fabless types", as many traditional IDMs are transitioning toward Fab-lite.

**Key Features**:

- In-house capacity is used for specialty processes/mature nodes, while advanced nodes are outsourced.
- Capital expenditure is lower than IDM, higher than Fabless.
- Greater supply chain control, but less flexibility than pure Fabless.
- Organizationally, it has both "internal factory" and "external foundry" management logic.

#### 2.2.6 Startup Fabless

Small team, limited cash flow, tight time-to-market, typically uses MPW/Shuttle for validation, uses design services for backend/DFT/packaging & test, and uses COT-lite or turnkey. Core risks include incorrect definition, immature IP, and insufficient funds for mass production.

**Key Features**:

- The first chip is usually not "cost-optimal", but rather "to quickly power on and validate the market".
- The team is mainly composed of architecture, front-end, and software, while backend/DFT/packaging & test rely on external resources.
- Commonly uses "COT + design services" to retain architectural sovereignty, while leveraging external execution power.
- Needs to reserve funds for respin and mass production ramp-up.

### 2.3 Relationships Between Types

- **Not mutually exclusive**: Broadcom, Marvell have both product business and custom silicon business; Qualcomm is a product-type Fabless; Apple is system self-research; Arm is IP-type. Many companies have multiple attributes simultaneously.
- **It evolves**: Product companies may spin off design services into a BU; system companies may spin off chip teams into separate companies; ASIC companies may accumulate IP platforms and launch reference chips; IP companies may extend into chiplet.
- **"COT company" is not a type**: It is just a short for "company that follows COT model". A product-type Fabless can be a COT customer, a system company can also be a COT customer, and an ASIC company can serve customers in a COT way for a certain project.

### 2.4 A 2x2: Who owns the demand, who owns the GDS

| | Customer owns the demand | Company owns the demand |
|---|---|---|
| **Company owns the GDS** | **COT customer / system self-research**: Customer defines the demand, the company itself or organizes a team to complete the GDS, directly interfaces with Foundry | **Product-type Fabless (COT)**: Company defines the product, does the design itself, directly interfaces with Foundry |
| **Partner owns the GDS** | **ASIC turnkey**: Customer defines the demand, ASIC company delivers the chip | **Product-type Fabless (turnkey)/ ASSP**: Company defines the product, but outsources the design/deliver |

> The core of this table is not "who writes the code", but "who owns the demand" and "who owns the GDS". The combination of the two dimensions results in four typical relationships, which also determine the risk, cost, and exit options.

### 2.5 COT capability maturity (self-assessment)

COT is not "yes" or "no", but a level of capability maturity. Companies can use this to determine whether they are suitable for pure COT, hybrid, or ASIC.

| Level | Feature | What It Can Do | Typical Risks |
|---|---|---|---|
| L1 Dependent | Has product/architecture, but no backend and mass production team | Can only do architecture/frontend, backend/packaging/test/manufacturing outsourced | Vendor lock-in, uncontrollable schedule |
| L2 Frontend | Has frontend/validation, lacks backend/DFT/Foundry engineering | Can do COT + design services | Backend/tapeout dependency on partners |
| L3 Backend | Has backend/DFT/signoff capabilities, packaging/test/supply chain outsourced | Can do relatively complete COT | Weakness in packaging/yield/production management |
| L4 Operational | Has Foundry engineering, packaging, testing, supply chain, quality system | Can do multi-project COT | Advanced packaging/chiplet capabilities insufficient |
| L5 Platform | Multi-product lines, platformized IP, advanced packaging/chiplet, global supply chain | Can do leading node COT and platform reuse | Organizational complexity, capital efficiency |

## 3. Overview of the Full Process: From Architecture Definition to Delivery

### 3.1 Ten Phases and Nine Gates

```mermaid
flowchart LR
  S0["S0 Market and Business Justification"] --> S1["S1 Product Definition and Specifications"]
  S1 --> S2["S2 Architecture Definition and Feasibility"]
  S2 --> S3["S3 Front-End Design and IP Integration"]
  S3 --> S4["S4 Verification, DFT, and Software Co-verification"]
  S4 --> S5["S5 Backend Physical Implementation and Signoff"]
  S5 --> S7["S7 Tape-out, Manufacturing, and Post-Silicon Debug"]
  S2 -.-> S6["S6 Process, Packaging, Testing, and Supply Chain Preparation"]
  S3 -.-> S6
  S5 -.-> S6
  S6 -.-> S7
  S7 --> S8["S8 Packaging Testing, Certification, and Ramp-up"]
  S8 --> S9["S9 Mass Production, Delivery, Field Support, and EOL"]
```

> S6 is not a stage that is done at the end, but rather a "Enablement/Production Preparation" stage that starts from S2 and runs in parallel. Many projects fail not because the design cannot be made, but because packaging, testing, substrate, and capacity are not prepared in advance.
>
> S0–S1 are the "input stages" before architecture definition and are listed here to indicate that architecture is not created out of nowhere; S2–S9 are typically referred to as the main flow from architecture to delivery.

| Stage | Core Question | Key Deliverables | Gate | COT Final Owner (A) | ASIC Final Owner (A) |
|---|---|---|---|---|---|
| S0 Market and Business Justification | Worth doing? | Business plan, target specification, budget | G0 Initiation | Customer CEO/Product Committee | Customer CEO/Product Committee |
| S1 Product Definition and Specification | What to do, what not to do? | PRD, system specification, compliance matrix | G1 Specification Freeze | Customer Product/System Owner | Customer Product Owner (ASIC Company is responsible for feasibility) |
| S2 Architecture and Feasibility | How to do it, can it be done? | Architecture specification, IP list, performance model, floorplan | G2 Architecture Review | Customer Chief Architect | ASIC Company Chief Architect (Customer approval) |
| S3 Frontend Design and IP Integration | Can it be turned into clean synthesizable RTL? | RTL, integration specification, lint/CDC report | G3 RTL Freeze | Customer Frontend Owner | ASIC Company Frontend Owner |
| S4 Verification, DFT and Software Co-simulation | How to prove it is correct? | Verification report, coverage, DFT specification, software version | G4 Verification Signoff | Customer DV Owner | ASIC Company DV Owner |
| S5 Backend Physical Implementation and Signoff | Can it be turned into manufacturable GDS? | GDS, STA/PV/IR/EM signoff report, tapeout package | G5 Tape-out Review | Customer Backend Owner | ASIC Company Backend Owner |
| S6 Process, Packaging, Testing and Supply Chain Preparation | Can it be manufactured, packaged, tested, and supplied? | Packaging specification, test program, qual plan, supply plan | G5 Tape-out/Production Preparation Review | Customer NPI/Operations Owner | ASIC Company NPI/Operations Owner |
| S7 Tape-out, Manufacturing and Post-silicon Debug | Can the first silicon be turned on? | First silicon, bring-up report, feature data, errata | G6 Power-on Exit | Customer Product Engineering/Post-silicon Owner | ASIC Company NPI/Post-silicon Owner |
| S8 Packaging Test, Certification and Production Ramp-up | Can it be stably, reliably, and low-costly mass-produced? | Qual report, test program, yield dashboard, PRQ | G7 Production Release | Customer Quality/Product Engineering Owner | ASIC Company Quality/NPI Owner |
| S9 Mass Production, Delivery, Field Support and EOL | How to continuously, stably, and profitably deliver? | Delivered chips, CoC, PCN, RMA/8D, EOL notice | G8 Continuous Mass Production | Customer Supply Chain/Sales Owner | ASIC Company Operations/Sales Owner |

> The "ASIC Final Responsibility (A)" in the table defaults to **full turnkey**. If it is design-only, backend-only, or front-end-only, the transfer point of A will shift or be split accordingly; see the variant table in 1.3 for details.

### 3.2 Time Scale

| Phase | Time Scale Reference | Notes |
|---|---|---|
| S1–S2 Product Definition and Architecture | 3–9 months | Greatly influenced by complexity, IP maturity, and process selection |
| S3 Front-End Design | 6–12 months | Overlaps with architecture, IP integration is the critical path |
| S4 Verification and Software | 6–12 months | Usually runs in parallel with front-end, longer for advanced SoCs |
| S5 Backend and Signoff | 3–6 months | May take longer for advanced nodes, MCMM, IR/EM |
| S6 Enablement and Mass Production Preparation | 3–9 months | Runs in parallel with S2–S5, packaging/substrate/test are long-cycle items |
| S7 Tape-out and Bring-up | 3–6 months | Mask + fab + packaging + first silicon debug |
| S8 Certification and Ramp-up | 3–6 months | Longer for automotive/industrial certification |
| **Total** | **18–36 months** | Common for advanced SoCs; mature nodes/small chips may take 12–24 months |

> The above is only a time scale reference, not a promise. The actual cycle depends on process node, chip complexity, IP maturity, team experience, Foundry/OSAT capacity, and customer decision speed.

### 3.3 Five Forms of Delivery

"Delivering a chip to the user" is not a single action. The form of delivery varies depending on the mode:

| Form | Content | Typical Mode | Customer Required Capabilities |
|---|---|---|---|
| Wafer | Un-cut wafer, customer performs CP/packaging and testing | Pure COT | Packaging and testing management, test engineering, yield analysis |
| KGD | Known good die, customer performs packaging | COT, chiplet | Advanced packaging, KGD testing, system integration |
| Packaged Product | Packaged and tested chip | ASIC, COT + OSAT | System verification, system/platform integration |
| Module/Board/System | SiP, OAM, PCIe card, reference design | ASIC, system self-research | System software, system/platform integration |
| Software/SDK/Documentation | Driver, SDK, compiler, errata, qual report | Both modes | Software integration, customer support |

> In the B2B context, "delivery to the user" may refer to delivery to the customer's customer (OEM/ODM), or to the end user. The contract should clearly define delivery milestones, acceptance criteria, quality responsibility, and RMA process.

### 3.4 Three Main Lines of the Full Process

A chip project is not a single line, but three parallel main lines:

| Main Line | Start | End | Key Gate |
|---|---|---|---|
| Technical Main Line | Specification → Architecture → RTL → GDS → Silicon → Mass Production | A producible product | G1–G7 |
| Business Main Line | Business justification → Contract → PO → Delivery → Collection | A sustainable business | G0, contract review, mass production release |
| Quality Main Line | Quality plan → DFT/verification → Qual → PRQ → DPPM | Customer satisfaction | G4, G7, G8 |

> Many projects "technically successful, commercially failed" because they focus only on the technical main line and neglect the business and quality main lines. The choice between COT/ASIC essentially determines how the three main lines are distributed between the customer and the supplier.

### 3.5 Transfer of Responsibility Focus

**In COT mode, the customer remains A throughout; in a typical full turnkey ASIC project, A transfers from the customer to the ASIC company after S1.** For variants like design-only or backend-only, the transfer point of A shifts accordingly. This is why ASIC contracts separate "specification responsibility" and "implementation responsibility."

| Stage | COT's A | ASIC's A | Customer's Role in ASIC Mode |
|---|---|---|---|
| S0–S1 | Customer | Customer | Decision-maker, Requirements Definer |
| S2–S5 | Customer | ASIC Company | Reviewer, Approver |
| S6–S8 | Customer | ASIC Company | Validator, Auditor |
| S9 | Customer | ASIC Company | Contract Manager, Customer Interface |

### 3.6 Full Process Narrative of the Two Models

**COT Mode (Full COT Example)**

1. The customer defines the product, architecture, process, and IP strategy, completing the business case.
2. The customer (with optional design services to supplement capabilities) completes front-end, verification, back-end, and signoff, and approves the GDS.
3. The customer directly places an order with the Foundry for tapeout/wafer and with the OSAT for packaging and test, and pays for IP/EDA.
4. The customer performs first silicon bring-up, qualification, mass production ramp-up, and delivery, while the Foundry/OSAT assumes manufacturing and packaging/test responsibilities as per the contract.
5. The customer bears the final responsibility for design functionality, product yield, inventory, and delivery, while retaining sovereignty over GDS, masks, and the supply chain.

**ASIC Mode (Full Turnkey Example)**

1. The customer proposes requirements/specifications, and the ASIC company handles architecture, feasibility, NRE/unit cost estimation.
2. The ASIC company completes front-end, verification, back-end, and DFT, with the customer reviewing and approving at each milestone.
3. The ASIC company places an order with the Foundry for tapeout and with the OSAT for packaging and test, managing IP/EDA and the supply chain.
4. The ASIC company performs bring-up, qualification, mass production ramp-up, and delivers the packaged and tested chip/module to the customer.
5. The customer pays based on NRE + unit cost, bearing the spec and market risks; the ASIC company assumes responsibility for design execution and delivery as per the contract.

These two narratives are the "skeleton," and Chapter 4 unfolds the "muscles and nerves" in stages: who is responsible for each stage, what is delivered, what constitutes passing, and how common failures occur.

## 4. Stage-by-Stage Breakdown: Who Does What When

> This chapter unfolds in the order of "from architecture definition to product delivery." Each stage provides: stage questions, main activities, COT/ASIC responsibility comparison, deliverables and gates, participating company roles, internal department involvement, and common failure modes.
>
> In the table, **A (Accountable)** refers to the person ultimately responsible, who makes the decision and takes the result; **R (Responsible)** refers to the main executor. A stage typically has only one A, but can have multiple R's. The following ASIC model is based on the **full turnkey** scenario by default; variations such as design-only, backend-only, etc., will have corresponding changes in A/R.

### 4.1 S0 Market Insight and Business Case

**The question this stage answers**: Is this chip worth doing? Should we use COT, ASIC, or directly buy an ASSP?

**Main Activities**

- Market and Customer Needs: TAM/SAM/SOM, target customers, alternatives, competitive landscape.
- Product Positioning: Differentiation in performance/cost/power/launch time.
- Business Model: Sales volume, pricing, lifecycle, gross margin, NRE, cash flow.
- Cost Model: Die size, wafer price, packaging, testing, yield, IP/EDA.
- Mode Selection: COT, ASIC, hybrid, purchasing ASSP, FPGA prototype.
- Financial and Risk: NPV/IRR, financing, technical risk, supply chain risk, compliance risk.

| Dimension | COT Model | ASIC Model |
|---|---|---|
| Final Responsibility (A) | Customer CEO/Product Committee | Customer CEO/Product Committee |
| Main Executor (R) | Customer Strategy/Product/Finance | Customer Strategy/Product/Finance + ASIC Company Sales/Solutions |
| Customer Role | Do the business case and investment decision themselves | Do the business case themselves, ASIC company provides NRE/unit cost estimation |
| Key External Interface | Foundry cost, IP quotation, design service quotation | ASIC company quotation, reference cases |
| Risk Mainly Lies With | Fixed investment, capacity, inventory | NRE sunk cost, supplier lock-in |

**Deliverables and Gates**: Business plan, target specifications, budget, schedule, procurement strategy; **G0 Initiation**.

**Roles Involved**: Market research institutions, distributors/channels, Foundry, ASIC company, IP supplier, financial advisor.

**Internal Departments Involved**: Strategy/investment, product management, marketing, sales, finance, PMO, legal.

**Common Failure Modes**

- Overestimating sales, underestimating NRE and mass production funding.
- Focusing only on chip unit price, without considering packaging/test/yield/inventory/logistics.
- Mismatch between process selection and product lifecycle.
- Not clearly defining "where the differentiation lies," resulting in homogenized products.

### 4.2 S1 Product Definition and Specifications

**Questions Addressed in This Phase**: What to do, what not to do? Which requirements are mandatory, which can be cut?

**Main Activities**

- Use cases and scenarios: Target application, workload, interface, environment, lifespan, customer system.
- Specifications: Performance, power consumption, area, temperature, packaging, pins, protocol, security, functional safety, reliability.
- Software: Boot, OS, driver, firmware, SDK, toolchain, virtualization, security.
- Business: Cost target, price, version/derivative, lifecycle, supply strategy.
- Compliance: Industry standards, certification, export control, customer special requirements.
- Requirements traceability: Each requirement has a source, priority, and acceptance method.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer product manager/system architect | Customer product manager; ASIC company solution architect responsible for feasibility |
| Main Execution (R) | Customer product/system/software/quality | Customer + ASIC company solution/architecture |
| Customer Role | Owns spec, decides priority and trade-offs | Proposes requirements, confirms spec, manages changes |
| Key External Interfaces | IP, Foundry, standard organizations, customer | ASIC company |
| Risk Mainly Lies With | Specification errors/migration | Specification errors (customer); implementation misunderstanding (ASIC company) |

**Deliverables and Gate**: PRD, system specification, interface specification, compliance matrix, cost target, schedule; **G1 Specification Freeze** (changes go through change control).

**Roles Involved**: OEM/ODM, software partners, IP supplier, standard organizations, certification bodies.

**Internal Departments Involved**: Product management, system architecture, software, FAE, quality, legal, finance.

**Common Failure Modes**

- Vague requirements, pushed forward with "we'll discuss it later."
- Missing critical use cases (e.g., low-power standby, hot swap, fault recovery).
- Incompatible interface/protocol versions, leading to IP or system rework.
- Power/cost targets discovered to be unachievable during the architecture phase.
- Specification sprawl without change control.

### 4.3 S2 Architecture Definition and Feasibility

**Questions Answered in This Phase**: How to do it? Can a feasible solution be found between PPA, cost, schedule, and risk?

**Key Activities**

- SoC Block Diagram: CPU/GPU/NPU/ISP/DSP, memory hierarchy (HBM/DDR), NoC/bus, high-speed interfaces (PCIe/CXL/Ethernet), peripherals.
- Performance Model: Bandwidth, latency, throughput, cache, concurrency, typical workload.
- Power/Thermal: Power budget, DVFS, power domains, package thermal design.
- Process Selection: Node, PDK, SRAM/IO library, IP availability, cost.
- IP Make-vs-Buy: In-house, third-party, hard/soft IP, chiplet partitioning.
- DFT/DFx, security, boot/debug, RAS architecture.
- Packaging/PCB Collaboration: Ball map, SI/PI, substrate, thermal management.
- Floorplan Trial, die size/cost estimation, schedule and risk.

| Dimension | COT Model | ASIC Model |
|---|---|---|
| Final Responsibility (A) | Customer Chief Architect | ASIC Company Chief Architect/Solution Owner (Customer Approved) |
| Main Execution (R) | Customer Architecture/IP/Backend/Packaging | ASIC Company Architecture/IP/Backend/Packaging |
| Customer Role | Approve architecture, process, IP selection | Provide system constraints, review architecture, approve |
| Key External Interfaces | IP, Foundry, EDA, Packaging/Substrate | ASIC Company Platform/IP/Foundry |
| Risk Mainly Lies With | Architecture/PPA/Process Selection | Architecture/PPA (ASIC Company); System Matching (Customer) |

**Deliverables and Gate**: Architecture specification, block specification, IP list, performance model, floorplan, cost model, risk list; **G2 Architecture Review**.

**Roles Involved**: IP, Foundry, EDA, Packaging/substrate, Design Services, Software Ecosystem.

**Internal Departments Involved**: Architecture, IP Management, Process/Device, Backend, Packaging, DFT, Security, Software, PMO, Finance.

**Common Failure Modes**

- PPA targets are not quantified, relying on "should be possible".
- IP is immature or unavailable, forcing architecture rework.
- Process selection focuses only on performance, not cost/capacity/IP ecosystem.
- Underestimating bandwidth, power, thermal, and packaging costs.
- Chiplet interface/interoperability risks are not validated in advance.

### 4.4 S3 Frontend Design and IP Integration

> Task-level breakdown is in 11.2.

**Questions Addressed in This Phase**: Can the architecture be transformed into clean, synthesizable, and verifiable RTL?

**Main Activities**

- RTL Design: Modules, SoC Integration, Clock/Reset, Low Power (UPF), CDC/RDC, Lint.
- IP Integration: Interface Adaptation, Register Mapping, Boot ROM, DFT-ready Design.
- Synthesis Trial: Early assessment of area, timing, and power.
- Design Review: Coding Standards, Version Control, Testability, Debuggability.
- Parallel with Verification/Backend/Software: Early exposure of integration issues.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer Frontend Lead | ASIC Company Frontend Lead |
| Main Execution (R) | Customer Frontend/SoC/IP | ASIC Company Frontend/SoC/IP |
| Customer Role | Owns RTL and Integration | Provides proprietary IP/specs, reviews milestones |
| Key External Interfaces | IP, EDA, Design Services | ASIC Company |
| Risk Mainly Lies With | IP delay, integration errors | ASIC Company execution; customer IP quality |

**Deliverables and Gates**: RTL, Integration Specification, Register Specification, Lint/CDC Clean, Synthesis Trial, IP Integration Signoff; **G3 RTL Freeze**.

**Roles Involved**: IP Supplier, EDA, Design Services, Verification Services.

**Internal Departments Involved**: Digital Frontend, SoC Integration, IP Management, Low Power, DFT, Software/Firmware, CAD.

**Common Failure Modes**

- IP is late, front-end team is idle.
- IP interface/timing/power intent is misunderstood.
- CDC/RDC issues are found only after back-end.
- Low power design is not carried through from architecture phase.
- Specification misunderstanding, RTL is inconsistent with system requirements.

### 4.5 S4 Verification, DFT, and Software Synergy

> The task-level expansion of verification/DFT is described in 11.2.4, 11.2.7, and 11.4.1.

**Questions addressed in this phase**: How to prove it is correct before tape-out, and ensure software is ready in sync?

**Main activities**

- DV plan, UVM testbench, VIP, coverage, regression.
- Formal verification, assertions, equivalence check.
- Simulation/Emulation/FPGA prototype: functionality, performance, power consumption, software bring-up.
- DFT architecture: scan, compression, MBIST/LBIST, boundary scan, test points.
- Software: boot, firmware, driver, OS, SDK, security, compatibility.
- Post-silicon verification plan: test points, debug interface, correlation with mass production testing.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer DV owner | ASIC company DV owner |
| Main Execution (R) | Customer DV/DFT/software | ASIC company DV/DFT/software |
| Customer Role | Owns verification signoff | Reviews plan, runs system software, accepts |
| Key External Interfaces | EDA, VIP, IP, Emulation lab | ASIC company |
| Risk mainly lies with | Verification escape | ASIC company execution; customer system software |

**Deliverables and Gates**: Verification report, coverage convergence, regression results, DFT specification/vectors, software version, post-silicon verification plan; **G4 Verification Signoff**.

**Involved company roles**: EDA, VIP, IP, software ecosystem, Emulation/FPGA lab, test foundry.

**Involved internal departments**: DV, formal verification, Emulation, DFT, software, firmware, system, security.

**Common failure modes**

- Coverage "looks good in numbers," but key scenarios are not covered.
- Specification changes are not synchronized with the verification plan.
- Software/drivers are delivered after silicon, causing delays in bring-up.
- Emulation resources are insufficient, leading to waiting for equipment.
- VIP itself has bugs, wasting debugging time.

### 4.6 S5 Backend Physical Implementation and Signoff

> Task-level details are in 11.3.

**Questions answered in this phase**: Can RTL be transformed into manufacturable and signoff-ready GDS?

**Main Activities**

- Synthesis, DFT insertion, floorplan, power grid, placement, CTS, routing, optimization.
- STA (MCMM, OCV/AOCV/POCV), IR/EM, SI, DRC/LVS/ANT/DFM.
- Metal fill, chip finishing, seal ring, scribe line, PCM/testline.
- Tapeout package: GDSII/OASIS, layer map, job deck, reticle floorplan.
- Mask data prep, OPC, MRC, mask ordering.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer backend owner | ASIC company backend owner |
| Main Execution (R) | Customer PD/STA/PV/PI/SI | ASIC company PD/STA/PV/PI/SI |
| Customer Role | Owns GDS and signoff | Reviews PPA/signoff report, approves tapeout |
| Key External Interfaces | Foundry, EDA, IP hardening, mask shop | ASIC company + Foundry |
| Risk Mainly Lies With | Timing/DRC/IR/EM | ASIC company execution; customer IP/constraints |

**Deliverables and Gates**: GDSII/OASIS, signoff report, tapeout package, mask data; **G5 Tape-out Review**.

**Involved Company Roles**: Foundry, EDA, IP hardening, mask shop, packaging/substrate.

**Departments Involved**: Backend, STA, PV, PI/SI, DFT, CAD, Process/Foundry Engineering, Packaging.

**Common Failure Modes**

- Timing/congestion/IR drop issues are only revealed at the last moment.
- DRC/LVS repeatedly iterated, missing mask scheduling.
- IP hardening is incomplete, lacking signoff models.
- Last-minute ECOs lead to signoff re-runs.
- Mask data/job deck errors result in expensive respins.

### 4.7 Process, Packaging, Testing, and Supply Chain Preparation

> Packaging/test/supply chain task-level breakdown is detailed in 11.3 and 11.6.

**Questions Addressed in This Phase**: Can the design be manufactured, packaged, tested, and supplied? This is the "enabling" phase that has been running in parallel since S2.

**Key Activities**

- Process: PDK/corner/library/Memory Compiler, mask rules, OPC/DFM, WAT/PCM.
- IP: Licensing, delivery, QA, hardening, compliance, version management.
- Packaging: Packaging selection, substrate, ball map, thermal, SI/PI, mechanical, reliability.
- Testing: DFT, ATPG, MBIST/LBIST, boundary scan, ATE program, probe card/load board, coverage, test time.
- Supply Chain: Foundry capacity, wafer start, mask ordering, OSAT/substrate, logistics, BCP.

| Dimension | COT Model | ASIC Model |
|---|---|---|
| Final Responsibility (A) | Customer NPI/Operations Lead | ASIC Company NPI/Operations Lead |
| Main Execution (R) | Customer Process/Packaging/Testing/Supply Chain + Foundry/OSAT | ASIC Company NPI + Foundry/OSAT |
| Customer Role | Directly managing suppliers | Reviewing/auditing, signing quality agreements |
| Key External Interfaces | Foundry, OSAT, substrate, test house | ASIC Company manages uniformly |
| Risk Mainly Lies With | Packaging/Testing/Capacity | ASIC Company; customer demand forecasting |

**Deliverables and Gate**: Package specification, test plan/program, qual plan, supply plan, NPI readiness; **G5 Tape-out/Volume Production Readiness Review** (can be merged with G5 as a sub-gate).

**Involved Company Roles**: Foundry, OSAT, Substrate Factory, Test Facility, IP, EDA, Equipment/Materials.

**Involved Internal Departments**: Process/Device, Foundry Engineering, Packaging, Test, Product Engineering, Reliability, Supply Chain, SQA.

**Common Failure Modes**

- Long lead time for substrate/packaging, no early order placed.
- Inadequate test coverage or excessive test time, leading to out-of-control volume production costs.
- Thermal design not meeting requirements, requiring rework on packaging solution.
- PDK version/model not aligned with design.
- Capacity not locked, unable to obtain wafer during volume production ramp-up.

### 4.8 S7 Tape-out, Manufacturing and Post-Silicon Debug

**Questions to be Answered in This Phase**: Can the first silicon die be powered up? Is a respin required?

**Main Activities**

- Mask manufacturing, wafer start, Fab process, WAT, CP (wafer sort).
- Packaging, first silicon bring-up, debug, characterization.
- Functional/performance/power/interface/compatibility verification.
- Errata compilation, software workarounds, respin decision.
- Yield analysis, FA (failure analysis), process/design corner analysis.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer Product Engineering/Post-Silicon Owner | ASIC Company NPI/Post-Silicon Owner |
| Main Execution (R) | Customer Post-Silicon/Design/Test + Foundry/OSAT | ASIC Company + Foundry/OSAT |
| Customer Role | Owns first silicon and debug | Participates in system verification, acceptance |
| Key External Interfaces | Foundry, mask shop, OSAT, FA lab | ASIC Company |
| Risk Mainly Lies With | Respin/yield/schedule | ASIC Company execution; customer specification/system |

**Deliverables and Gate**: First silicon, bring-up report, characteristic data, errata, yield report, respin decision; **G6 Power-up Exit**.

**Company Roles Involved**: Foundry, mask shop, OSAT, test foundry, FA laboratory, EDA, debug equipment.

**Internal Departments Involved**: Product engineering, post-silicon validation, design (front-end/back-end), test, reliability, Foundry engineering, FA.

**Common Failure Modes**

- No boot on first silicon, software/clock/reset/power issues.
- Functional bugs requiring metal respin, killing both cost and time.
- Timing marginal, unstable in corner conditions.
- Low yield, unable to determine whether design or process-related.
- Packaging/substrate issues leading to system-level failure.

### 4.9 S8 Packaging Test, Certification, and Mass Production Ramp-Up

**Questions Addressed in This Phase**: Can it be mass-produced stably, reliably, and at low cost?

**Main Activities**

- Test program correlation, CP/FT, burn-in, SLT (system-level test).
- Reliability: HTOL, THB, HAST, ESD, latch-up, temperature cycling.
- Certification: JEDEC, AEC-Q100, ISO 26262 functional safety, PPAP (automotive).
- Yield ramp-up, binning, SPC, DPPM, FA.
- Mass production release (PRQ), supplier quality, customer audit.

| Dimension | COT Mode | ASIC Mode |
|---|---|---|
| Final Responsibility (A) | Customer quality/product engineering lead | ASIC company quality/NPI lead |
| Main Execution (R) | Customer test/reliability/quality + OSAT | ASIC company + OSAT/test foundry |
| Customer Role | Owns mass production release | Audit/acceptance, signs quality agreement |
| Key External Interfaces | OSAT, test foundry, reliability lab, certification body | ASIC company |
| Risk Mainly Lies With | Qual fail/test escape/yield | ASIC company; customer application conditions |

**Deliverables and Gate**: Qual report, test program release, yield dashboard, PRQ, PPAP; **G7 Mass Production Release**.

**Company Roles Involved**: OSAT, test foundry, reliability lab, certification body, Foundry.

**Internal Departments Involved**: Test, product engineering, reliability, quality, SQA, supply chain, FA.

**Common Failure Modes**

- qual failure, requires design/encapsulation/process changes.
- test escape, client DPPM exceeds standard.
- yield cannot be improved, cost model fails.
- automotive/industrial certification cycle underestimated.
- test program/hardware lacks version control, leading to inconsistency in mass production.

### 4.10 S9 Mass Production, Delivery, Field Support and EOL

**This phase answers the question**: How to deliver continuously, stably, and profitably?

**Main Activities**

- Demand forecasting, wafer start, packaging/test orders, inventory, logistics.
- Distributor/ODM/OEM delivery, client bring-up, FAE support.
- RMA/FA, PCN, 8D, DPPM improvement, cost reduction.
- Second source, BCP (business continuity), EOL/LTB (last purchase).
- Quarterly business review (QBR), customer satisfaction, long-term supply commitment.

| Dimension | COT Model | ASIC Model |
|---|---|---|
| Final Responsibility (A) | Customer supply chain/sales manager | ASIC company operations/sales manager |
| Main Execution (R) | Customer supply chain/sales/FAE + Foundry/OSAT/distributor | ASIC company operations/sales/FAE |
| Customer Role | Directly manages channels and customers | Delivered through ASIC company |
| Key External Interface | Distributor, ODM, OEM, logistics | ASIC company |
| Risk Mainly Lies With | Inventory/delivery/quality | ASIC company; customer forecast |

**Deliverables and Gate**: Delivering chips, CoC, PCN, RMA/8D, EOL notice, QBR; **G8 Continuous Mass Production** (no endpoint, continuous operation).

**Involved Company Roles**: Distributor, ODM, logistics, test factory, FA laboratory, certification body.

**Involved Internal Departments**: Supply chain, sales, FAE, quality, customer service, finance, legal.

**Common Failure Modes**

- Insufficient capacity allocation, leading to customer supply interruption.
- Quality escape leading to recall/claim.
- Logistics/customs/exchange rate issues.
- PCN not notified in advance, leading to customer certification failure.
- No LTB plan for EOL, making it impossible for customers to stock up.

## 5. Industry Role Map: What Each Company is Responsible For

### 5.1 Role Summary Table

| Role | Core Value | Revenue Model | Position in COT | Position in ASIC | Representative (Example) |
|---|---|---|---|---|---|
| EDA | Design tools, simulation, implementation, signoff, packaging/PCB | License/Subscription/Service | Customer direct procurement | ASIC company procurement | Synopsys, Cadence, Siemens EDA, Ansys, Keysight, Huada Ninth Heaven, Guolin Electronics |
| IP | Reusable processor/interface/memory/analog/security IP | License + Royalty | Customer direct licensing | ASIC company licensing | Arm, Synopsys, Cadence, Imagination, VeriSilicon, Alphawave, Rambus, Arteris, SiFive |
| Foundry | Wafer manufacturing, PDK, process, capacity | Wafer price | Customer direct contract | ASIC company contract | TSMC, Samsung Foundry, Intel Foundry, GlobalFoundries, UMC, SMIC, Hua Hong, X-FAB, Tower |
| Mask shop | Mask manufacturing, OPC, mask data service | Mask price | Customer/Foundry | ASIC company/Foundry | Photronics, Toppan, DNP, Foundry internal mask shop |
| OSAT | Packaging, assembly, testing | Service fee | Customer direct contract | ASIC company contract | ASE, Amkor, JCET, TFME, ChipMOS, KYEC, UTAC |
| Design service/ASIC company | Architecture, design, backend, DFT, tapeout, mass production delivery | NRE + per-unit gross margin + royalty | Optional external brain/hand | General contractor | Alchip, GUC, Faraday, VeriSilicon, Socionext, Broadcom Custom Silicon, Marvell Custom, ASICLAND, PGC |
| Product-type Fabless (often COT customer) | Product definition, brand, channel, system ecosystem | Chip ASP | Total integrator | Customer | Qualcomm, MediaTek, NVIDIA, AMD, HiSilicon, Great Wall, Weir |
| System/CSP self-research | System differentiation, TCO, supply security | System/service revenue | Total integrator | Customer | Apple, Google, Amazon, Microsoft, Meta, Tesla |
| Distributor | Channel, logistics, payment terms, demand creation, FAE | Gross margin | Channel | Channel | Arrow, Avnet, WPG, China Electronics Port |
| ODM/OEM/Module | Board/system/module design, system integration | System/whole machine revenue | Customer | Customer | Foxconn, Quanta, Wistron, Compal, Pegatron, Luxshare |
| Test factory/ATE | Test program, test hardware, mass production testing | Service fee/equipment | Supplier | Supplier | Advantest, Teradyne, KYEC, ChipMOS |
| Substrate/Material | Packaging substrate, interposer, TIM, underfill | Material sales | Supplier | Supplier | Ibiden, Shinko, Unimicron, AT&S, Shenzhen Nanshan Circuit, XingSen Technology |
| Equipment/Material | Lithography, etching, deposition, measurement, material | Equipment/material sales | Upstream | Upstream | ASML, Applied Materials, Lam, TEL, KLA, NAURA, AMEC |
| Standard organization/Alliance | Interface, testing, quality, interoperability standards | Membership fee/certification | Influencer | Influencer | JEDEC, PCI-SIG, UCIe, OCP, IEEE, AEC |
| Professional service | Law, FA, reliability, insurance, consulting | Service fee | Support | Support | Law firm, FA laboratory, insurance broker, consulting company |

> The "representatives" in the table are just examples and do not constitute a complete list, nor do they imply that these companies only engage in one type of business. Many companies span multiple roles (e.g., Broadcom/Marvell have both products and custom silicon; Samsung has both Foundry and products).

We can understand the industry roles as being divided into four layers:

| Layer | Main Role | Responsibilities in a Chip Project |
|---|---|---|
| Tool and IP Layer | EDA, IP, VIP | Provide design tools, reusable modules, and verification models |
| Manufacturing and Packaging & Test Layer | Foundry, Mask shop, OSAT, Substrate/Materials, Equipment/Materials | Transform GDS into a working chip, providing capacity, process, and packaging & test |
| Design and Delivery Layer | ASIC Company, Design Service | Undertake architecture/design/backend/tape-out/mass production, delivering the chip |
| Product and System Layer | Product-type Fabless, System/CSP, ODM/OEM, Distributor | Define products, software ecosystem, channels, and system integration, facing the end customer |

> COT customers stand at the "Product and System Layer" but directly penetrate into the "Manufacturing and Packaging & Test Layer"; ASIC customers stand at the "Product and System Layer" and outsource the entire "Design and Delivery Layer" to others. The lower the layer, the heavier the capital and engineering investment; the higher the layer, the closer it is to the customer and brand.

### 5.2 Contract Flow and Information Flow of the Two Models

```mermaid
flowchart TB
  subgraph COT["COT model: the customer is the lead integrator"]
    C1["COT Customer / Product Company"] -->|"Wafer Contract"| F1["Foundry"]
    C1 -->|"Packaging and Test Contract"| O1["OSAT"]
    C1 -->|"IP License"| I1["IP Provider"]
    C1 -->|"EDA License"| E1["EDA Provider"]
    C1 -.->|"Optional: Design Services"| D1["Design Service Company"]
    C1 -->|"Chip/Module"| X1["Distributor / ODM / OEM"]
  end
  subgraph ASIC["ASIC Mode: ASIC Company is the Prime Contractor"]
    C2["Customer"] -->|"Requirements + NRE"| A2["ASIC Company"]
    A2 -->|"GDS / Tape-out"| F2["Foundry"]
    A2 -->|"Packaging and Test"| O2["OSAT"]
    A2 -->|"IP License"| I2["IP Provider"]
    A2 -->|"EDA License"| E2["EDA Provider"]
    A2 -->|"Finished Chip"| C2
  end
```

**Information Flow**: COT customers typically have direct visibility into Foundry's WIP, yield, OSAT test yield and quality data; ASIC customers usually understand the progress through reports and meetings from the ASIC company, with the depth depending on the contract, system integration and audit rights. **Information transparency itself is a negotiation leverage.**

**COT Contract Flow**:

- Customer ↔ foundry: wafer pricing, masks, tape-out, capacity, forecasts, yield, payment, confidentiality, and process changes.
- Customer ↔ OSAT: packaging and test prices, package qualification, test-program ownership, probe cards and load boards, yield, capacity, and quality.
- Customer ↔ IP and EDA suppliers: IP licence scope, process node, deliverables, support, royalties, and indemnity. EDA terms cover licence type, compute resources, support, and versions.
- Customer ↔ design services (optional): statement of work, milestones, ownership of deliverables, warranty, and IP assignment.
- Customer ↔ distributor, ODM, or OEM: supply, pricing, payment terms, field application support, and returns.

**Contracts under the ASIC model**

- Customer ↔ ASIC provider: requirements, NRE, milestones, unit price, royalties, mask and GDS ownership, IP ownership, warranty, yield, respins, and continuity of supply.
- ASIC provider ↔ foundry, OSAT, IP and EDA vendors: the provider manages these contracts. The customer typically has audit rights and a quality agreement.
- ASIC provider ↔ customer: the provider delivers finished chips or modules for customer acceptance.

**Hybrid model**

- Customer ↔ foundry: the customer retains the wafer contract and owns the GDS.
- Customer ↔ design services: the customer outsources back-end design, DFT, verification, or physical implementation.
- Customer ↔ OSAT: the customer signs the packaging and test contract or delegates its management to the design service provider.
- Contract boundaries must reflect responsibility for GDS and tape-out. Otherwise, each party can hold another responsible when problems arise.

### 5.3 Companies closer to the customer capture more value

The value chain follows a “smile curve”:

- **Upstream IP/EDA**: High margin, reusable, charged by license/royalty, high added value.
- **Wafer Fabrication**: Capital intensive, utilization driven, strong pricing power for process leaders.
- **Packaging and Test**: Driven by scale, quality, and cost, relatively low added value, but advanced packaging is improving.
- **Design Services/ASIC**: Engineering leverage, NRE + per-unit margin, affected by customer concentration and project success rate.
- **Product-based Fabless**: Product margin, brand, software ecosystem, distribution, high added value.
- **System/Brand**: Closest to end users, capturing the final market value.

COT allows product companies to retain the added value of design, supply chain, and customer relationships within the company; the ASIC model allows product companies to purchase design capabilities using NRE, converting fixed costs into variable costs. **Choosing which model essentially involves a trade-off between "value capture" and "risk bearing."**

### 5.4 Boundaries Between Roles and Common Conflicts

| Interface | Common Conflicts | Contract/Management Leverage |
|---|---|---|
| Foundry–Customer | Yield attribution, tape-out review, process change, capacity allocation | Wafer acceptance criteria, PCN, yield report, capacity agreement |
| Foundry–OSAT | Packaging compatibility, assembly yield, bump/substrate | Package design rule, co-design review, yield data sharing |
| ASIC Company–Customer | Specification change, schedule, prospect IP, mask ownership, respin cost | SOW, change control, IP schedule, mask ownership, respin cap |
| IP–Integration Party | IP bug vs integration bug, process compatibility, support response | IP QA report, integration guide, warranty, indemnity |
| EDA–Design House | Tool bug vs process misuse, license shortage | Support contract, regression, flow review |
| Distributor–FAE | Demand creation vs technical support, inventory vs project | Channel agreement, FAE SLA, forecast |
| ODM–Foundry | Design-in, second source, BOM cost | Reference design, PCN, second source approval |

> These conflicts exist in both COT and ASIC, but the "who coordinates" differs: COT is coordinated by the customer's integration team, while ASIC is coordinated by the ASIC company's project/customer team.

### 5.5 New Roles Introduced by Advanced Packaging and Chiplet

Chiplet breaks down "a single chip" into multiple dies + advanced packaging, changing the boundary of COT/ASIC:

- **Multi-die Supply**: CPU/GPU/IO/HBM may come from different suppliers, and the customer needs to coordinate die supply, KGD, and interposer.
- **Advanced Packaging**: CoWoS, EMIB, Foveros, InFO, 2.5D/3D, packaging becomes key for performance/cost/yield.
- **Testing**: KGD testing, die-to-die interconnect testing, system-level testing (SLT) is more important.
- **Standards**: UCIe, BoW, OpenHBI, etc., for die-to-die interface standards.
- **Contracts**: Die supply contracts, packaging contracts, testing contracts, IP licensing cross, much more complex than single-die.

COT customers need stronger system integration and advanced packaging capabilities; ASIC companies may provide chiplet platforms, but the customer still needs to define die combinations and software architecture.

## 6. Internal Functional Departments: From Marketing to RMA

> This chapter answers the question "Once inside the company, who is responsible for what." Department names may vary across different companies, but the functions are generally correspondingly aligned. The following is organized into three groups: "Product/Architecture/Research and Development", "Process/Packaging and Test/Quality/Supply Chain", and "Business/Project/Support".

### 6.1 Product, Architecture, and R&D

| Department | Core Responsibilities | Key Deliverables | Main External Interfaces | Main Phases |
|---|---|---|---|---|
| Strategy/Investment | Technology roadmap, capital allocation, M&A, ecosystem investment | Strategic planning, investment memorandum | Board of Directors, Foundry, investment institutions | S0 |
| Product Management/Product Line | Product roadmap, PRD, pricing, version, lifecycle | PRD, roadmap, business plan | Customers, sales, R&D | S0–S2, S9 |
| Market/Competitive Analysis | Market model, competitive analysis, positioning, launch | Market model, launch plan | Market research, distributors | S0, S9 |
| Sales/Big Customer/BD | Design win, contracts, revenue, customer relationship | Design win, forecast, contracts | OEM/ODM, distributors | S0, S9 |
| System Architecture | System-level partitioning, use cases, performance/power targets, soft-hard interface | System specification, performance model | System vendor, software partners | S1–S2 |
| SoC Architecture | Block diagram, interconnect, memory, clock/power, IP selection, floorplan | SoC specification, IP list, floorplan | IP, Foundry, backend | S2 |
| Digital Frontend/SoC Integration | RTL, integration, CDC, low power, lint | RTL, netlist, integration specification | IP, verification, backend | S3 |
| Verification/Formal/Emulation | DV plan, UVM, coverage, formal, emulation | Verification report, coverage, regression results | EDA, VIP, IP | S3–S4 |
| Analog/Mixed-Signal/RF | AMS, RF, SerDes, PMIC, IO, ESD | Circuit, layout, model | Foundry, IP, packaging | S2–S5 |
| DFT | DFT architecture, ATPG, MBIST/LBIST, boundary scan | DFT specification, test vectors | Test, backend, OSAT | S4–S6 |
| Backend/STA/PV | Synthesis, P&R, CTS, timing, DRC/LVS, IR/EM | GDS, signoff report | Foundry, EDA, IP | S5 |
| IP Management | Make-vs-buy, licensing, delivery, integration, version | IP list, integration guide | IP supplier, legal | S2–S3 |
| Software/Firmware/SDK | Boot, driver, OS, compiler, runtime, toolchain | SDK, driver, release | Customers, OS ecosystem | S1–S9 |
| Security/Functional Safety | Security architecture, certification, ISO 26262, TEE | Security specification, certification report | Certification body, customer | S1–S8 |

### 6.2 Process, Packaging, Quality, and Supply Chain

| Department | Core Responsibilities | Key Deliverables | Main External Interfaces | Main Phases |
|---|---|---|---|---|
| Process/Die/Foundry Engineering | Process selection, PDK, corner, tape-out, WAT/yield | Process specification, tape-out package, yield report | Foundry | S2–S8 |
| Packaging Engineering | Packaging selection, substrate, ball map, thermal, SI/PI | Packaging specification, substrate design | OSAT, substrate manufacturer | S2–S6 |
| Test Engineering | Test strategy, ATE program, probe card/load board | Test program, test hardware | OSAT, ATE vendor | S4–S8 |
| Product Engineering/NPI | Bring-up, characterization, yield, binning, PRQ | Characterization report, yield model, PRQ | Foundry, OSAT, customer | S7–S9 |
| Reliability/Quality/FA | Qual, QMS, AEC-Q100, FA, RMA | Qual report, FA report, quality system | Laboratory, certification body, customer | S6–S9 |
| Supply Chain/Operations | Demand planning, wafer start, OSAT/substrate, inventory, logistics | Supply plan, PO, delivery | Foundry, OSAT, distributor | S6–S9 |
| Procurement/Supplier Quality | Supplier selection, audit, quality agreement, CoC | Contract, audit report | Supplier | S6–S9 |
| Customer Quality/Service | RMA, 8D, PCN, customer audit, satisfaction | 8D, CoC, PCN | Customer | S9 |

### 6.3 Business, Project, and Support

| Department | Core Responsibilities | Key Deliverables | Main External Interfaces | Main Phases |
|---|---|---|---|---|
| PMO/Project Management | Planning, budgeting, risk, gate, cross-department coordination | Project plan, status report, gate review | All departments, customer | S0–S9 |
| CAD/EDA/IT | Process, license, computing power, PDK management, data security | Design process, infrastructure | EDA, IT | S2–S9 |
| Legal/IP/Compliance | Contracts, IP ownership, export control, NDA, patents | Contracts, IP inventory, compliance opinion | Customer, supplier, lawyer | S0–S9 |
| Financial/Cost | COGS, NRE capitalization, pricing, ROI, exchange rate | Cost model, P&L | Supplier, customer | S0–S9 |
| Documentation/Configuration Management | Version, ECO, release, archiving | Configuration baseline, release note | R&D, customer | S3–S9 |
| Human Resources/Organization | Recruitment, training, performance, capability building | Organizational plan, training | Universities, recruitment agencies | S0–S9 |

### 6.4 Phase–Department Mapping

| Stage | Leading Department | Strong Collaboration Department | Key External Roles |
|---|---|---|---|
| S0 Business Case | Strategy/Product/Finance | Market/Sales/Legal | Market Research, Foundry, ASIC Provider |
| S1 Product Definition | Product Management/System Architecture | Software/Quality/Legal/FAE | Customer, IP, Standards Organization |
| S2 Architecture | Architecture/IP/Backend | Packaging/DFT/Software/Process | IP, Foundry, EDA |
| S3 Frontend | Digital Frontend | Verification/IP/DFT/Backend | IP, EDA |
| S4 Verification | Verification/DFT/Software | Frontend/Backend/Test | EDA, VIP, Lab |
| S5 Backend | Backend | DFT/Process/Packaging/CAD | Foundry, EDA, Mask Shop |
| S6 Enablement/NPI | Process/Packaging/Test/Supply Chain | Product/Quality/Purchasing | Foundry, OSAT, Substrate, Test Facility |
| S7 Tape-out/Bring-up | Product Engineering/Silicon Backend | Design/Test/Process/FA | Foundry, OSAT, FA Lab |
| S8 Certification/Scaling | Test/Product/Quality | Reliability/Supply Chain/FA | OSAT, Test Facility, Certification Body |
| S9 Mass Production/Deliver | Supply Chain/Sales/FAE | Quality/Finance/Legal | Distributor, ODM, OEM |

### 6.5 Organizational Differences Across Different Types of Companies

The weight of the same function varies significantly across different types of companies:

| Function | Product-type Fabless | ASIC Company | System Self-research | IP Company |
|---|---|---|---|---|
| Product Definition | Core | Customer Project | Core | IP Roadmap |
| Architecture | Core | Core | Core | IP Architecture |
| Front-end | Core | Core | Core | IP Design |
| Back-end | Core (COT) | Core | Partial/Outsourced | None |
| Foundry Engineering | Core | Core | Core | None |
| Packaging and Test | Core | Core | Partial | None |
| Supply Chain | Core | Core | Core | None |
| Software | Core | Support | Core | Support |
| Sales | Product Channel | Customer Project | Internal | IP Licensing |
| Legal | Core | Core | Core | Core |
| PMO | Core | Core | Core | Weak |

> In the table, "Core" indicates that the function is a key capability the company must master, but does not mean it must have its own assets. For Fabless companies, "Packaging and Test" typically involves managing OSATs, rather than owning a packaging and test facility; "Foundry Engineering" refers to managing the process interface with the Foundry, rather than owning a wafer fab.

**Interpretation**:

- **Product-type Fabless**: Product marketing, brand, channel, and software ecosystem have high weight; large companies build their own back-end/ supply chain and go with COT.
- **ASIC Company**: Customer project, solution architecture, project management, IP reuse, and information security have high weight; product marketing is weak, and sales are "project-based sales".
- **System Self-research**: System architecture, software, and workload understanding have high weight; the chip team may not include sales/channels, but needs stronger internal customer management.
- **IP Company**: IP productization, documentation, QA, licensing legal, and ecosystem cooperation have high weight; no functions related to wafer fab, packaging and test, or supply chain.

### 6.6 Organization Capability Checklist

| Capability | Pure COT | Pure ASIC | Hybrid |
|---|---|---|---|
| Architecture Definition | Mandatory | Customer + ASIC Company | Customer |
| Frontend Design | Mandatory | ASIC Company | Customer |
| Verification | Mandatory | ASIC Company | Customer/Partner |
| Backend/DFT | Mandatory | ASIC Company | Partner |
| Foundry Engineering | Mandatory | ASIC Company | Customer/Partner |
| Packaging/Test | Mandatory | ASIC Company | Partner |
| Supply Chain | Mandatory | ASIC Company | Customer |
| Customer Project/PMO | Mandatory | ASIC Company | Shared |
| Software | Depends on Product | Depends on Product | Depends on Product |
| Legal/IP | Mandatory | Mandatory | Mandatory |

> If an item is marked as "Mandatory" but the company does not have the capability, either hire/build a team or clearly define in the contract who is responsible, how to audit, and how to exit. **"Outsourcing" does not equal "Liability exemption".**

## 7. Business and Contract: How Control Transforms into Clauses

### 7.1 Contract Structure of COT

COT customers typically sign multiple contracts, forming a "contract cluster":

- **Foundry Agreement**: Wafer price, mask cost, tape-out cost, MPW/Shuttle, forecast, capacity allocation, lead time, yield, payment, NDA, process change notice, FA.
- **OSAT Agreement**: Packaging/test price, package qualification, test program ownership, probe card/load board, yield, capacity, quality, RMA.
- **IP License**: Scope of license (project/product/process/geographic area), deliverables, support, royalty, indemnity, escrow.
- **EDA License**: License type, computing power, support, cloud, version.
- **Design Service Agreement**: Statement of Work (SOW), milestones, deliverables ownership, warranty, IP assignment, acceptance criteria.
- **Mask Ownership**: Customers typically fund/own mask data; physical custody, usage rights, and transfer rights of masks may be separated. The key is whether the customer can transfer the design to another Foundry/OSAT.
- **Quality/Supplier Management**: Customers are responsible for the quality system, PCN, changes, and audits of Foundry/OSAT.

### 7.2 Contract Structure of ASIC

The ASIC model is typically "main agreement + project SOW":

- **Master agreement**: Confidentiality, IP, liability, warranty, termination, audit, compliance.
- **SOW**: Scope, spec, milestone, deliverables, acceptance criteria, schedule, change process.
- **NRE**: Payment by milestone (spec, RTL, tape-out, bring-up, qual, PRQ).
- **Unit price**: Wafer/package/test/margin; volume tier; annual price reduction; exchange rate/raw material adjustment.
- **Royalty**: Based on sales volume/sales revenue, common in IP-intensive or long-life cycle projects.
- **Mask/GDS ownership**: Belongs to ASIC company or customer, depending on negotiation; customer should strive for "second source rights" or "escrow".
- **Test program/test hardware ownership**: Ownership and reuse rights of test program, probe card, load board, socket, which affect second source and mass production switch.
- **IP ownership**: Background IP belongs to ASIC company or third party; foreground IP belongs to customer, ASIC company, or shared; license-back clause should be included.
- **Warranty/yield/quality**: ASIC company is responsible for design execution and delivery quality as per contract, but spec responsibility lies with the customer; yield/DPPM should have clear metrics.
- **Respin**: Who bears the cost, maximum number of times, impact on schedule.
- **Supply continuity**: Capacity guarantee, escrow, second source, EOL/LTB.
- **Termination**: Termination conditions, incurred costs, IP/data handover.

### 7.3 Key Clause Comparison

| Clause | COT | ASIC | Risk Ownership |
|---|---|---|---|
| GDS Ownership | Customer | ASIC Company or Customer (negotiable) | Decision on Exit/Portability |
| Mask Ownership | Customer-funded/owned, Foundry holds custody | ASIC Company or Customer | Decision on Respin/Second Source |
| Foundry Contract | Customer signs directly | ASIC Company signs | Capacity/Price/Delivery |
| OSAT Contract | Customer signs directly | ASIC Company signs | Packaging/Test/Quality |
| NRE | Customer bears mask/IP/EDA/team | Customer pays ASIC NRE | Initial Cash Flow |
| Per Unit Price | Customer pays wafer/package/test | ASIC Company quotes | Mass Production Cost |
| Yield | Customer bears product yield | ASIC Company bears/quotes per contract | Cost/Delivery |
| Capacity | Customer locks in | ASIC Company locks in | Supply Interruption Risk |
| Design Functionality | Customer responsible | ASIC Company responsible (per spec) | Functionality/Performance |
| Specification | Customer responsible | Customer responsible (ASIC Company shares if involved) | Requirements/Change |
| Foreground IP | Customer | ASIC Company/Customer/Shared | Long-term Asset |
| Respin | Customer bears | Allocated per contract/with cap | Cost/Progress |
| Warranty | Customer to end-user | ASIC Company to customer | Claims/Recall |
| Supply Continuity | Customer manages | ASIC Company commits, customer may request escrow | Long-term Supply |
| Exit/Portability | Customer owns GDS, easier | Locked, requires GDS/escrow/second source | Bargaining Power |

### 7.4 Pricing and Cost Structure

| Cost Item | COT | ASIC |
|---|---|---|
| Mask | Customer directly bears | Included in NRE |
| Wafer | Customer directly pays | Included in unit price |
| Packaging/Test | Customer directly pays | Included in unit price |
| Yield Loss | Customer bears | ASIC company pricing/assumed |
| IP | Customer licensing | ASIC company/customer licensing |
| EDA | Customer procurement | ASIC company procurement |
| Team | Customer self-built | ASIC company |
| Operation/Supply Chain | Customer self-built | ASIC company |
| ASIC Company Gross Margin | None | Included in NRE/unit price |

**Cost Advantages of COT** come from:

- No NRE gross margin and per-unit gross margin from the ASIC company layer.
- Direct visibility into wafer/packaging/test prices, facilitating cost reduction.
- Design and supply chain capabilities are accumulated as long-term assets.

**Cost Disadvantages of COT** come from:

- Fixed upfront investments in team, EDA, IP, and mask.
- Fixed costs cannot be spread thinly when production volume is insufficient.
- Yield/inventory/respin risks are self-assumed.
- Complexity of managing multiple suppliers.

**Cost Advantages of ASIC** come from:

- Controllable upfront cash flow with predictable NRE.
- No need to maintain a full team.
- Scale effect and supply chain bargaining power of the ASIC company.
- Faster time-to-market with low opportunity cost.

**Cost Disadvantages of ASIC** come from:

- NRE and per-unit gross margin include the ASIC company's profit.
- Long-term production costs may be higher than COT.
- Difficulty in switching suppliers, weak bargaining power.
- Low visibility into supply chain/WIP.

> Conclusion: **Do not only compare NRE or unit price, but compare the total cost of ownership (TCO) and return adjusted for risk.**

## 8. How to Choose: COT, ASIC, or Hybrid

### 8.1 Decision Dimensions

| Dimension | Key Question | More COT-Friendly | More ASIC-Friendly | Weight Suggestion |
|---|---|---|---|---|
| Annual Shipments/Lifecycle Revenue | Can fixed costs be amortized? | High volume/long lifecycle | Low volume/short lifecycle | 25% |
| Silicon Differentiation | Is the chip a core competitive advantage? | Yes, and requires customization | No, reference solutions can be used | 15% |
| Team Capability | Do you have architecture/backend/supply chain teams? | Complete team available | Large team gap | 15% |
| Time-to-Market | Is a six-month delay fatal? | Acceptable longer cycle | Needs to be fast | 10% |
| Process/IP | Do you need leading process/special IP? | Required and available | ASIC company has ready platform | 10% |
| Supply Chain Control | Is supply disruption fatal? | Yes | Acceptable supplier management | 10% |
| Capital/Risk | Can you bear mask/respin/inventory? | Yes | No | 10% |
| Compliance/Customer Requirements | Do you need localization/traceability? | High | Medium | 5% |

### 8.2 Break-Even Calculation

Simplified model:

```text
COT Total Cost  = COT Fixed Cost + COT Per-Unit Variable Cost × Volume
ASIC Total Cost = ASIC NRE + ASIC Per-Unit Price × Volume

Break-Even Volume V* = (COT Fixed Cost - ASIC NRE) / (ASIC Per-Unit Price - COT Per-Unit Variable Cost)
```

> If the numerator is negative, it indicates that COT's fixed investment is lower than ASIC NRE, and COT is cost-effective; if the denominator is negative, it indicates that COT's per-unit variable cost is higher than ASIC's unit price, and COT is not cost-effective. The formula only answers the "cost crossover point," not whether "you should do COT."

**Example (for illustration only, not a quotation)**:

- COT Fixed Cost: 80 million yuan (team, EDA, IP, mask, testing/packaging development).
- COT Per-Unit Variable Cost: 120 yuan (wafer, packaging, testing, yield loss, logistics).
- ASIC NRE: 50 million yuan.
- ASIC Per-Unit Price: 200 yuan.

```text
Break-even volume = (CNY 80 million − CNY 50 million) / (CNY 200 − CNY 120)
                  = 375,000 chips
```

- At 200,000 chips, COT costs about CNY 104 million (80 + 24 million), versus CNY 90 million (50 + 40 million) for ASIC. ASIC costs less.
- At one million chips, COT costs about CNY 200 million (80 + 120 million), versus CNY 250 million (50 + 200 million) for ASIC. COT costs less.

> This model is only for "order of magnitude judgment" and does not consider time value, risk, yield ramp-up, inventory, exchange rate, quality cost, supply chain security. Real decision-making should weight these factors.

### 8.3 Scoring Table

It is recommended to use a weighted scoring table to turn "intuition" into "discussable assumptions." The template is in Appendix B, with the basic steps:

1. Score each item according to the dimensions in 8.1 (1–5 points), scoring COT and ASIC separately; 1 point = clearly unfavorable, 3 points = neutral, 5 points = clearly favorable.
2. Hold a meeting to calibrate the three most disputed items, record the reasons, and avoid "having a conclusion before finding reasons."
3. Weighted sum; if the difference between the two is less than 10%, prioritize a hybrid model or phased decision.
4. Set a veto for "must-have" items (GDS ownership, supply chain security, compliance, IP).
5. Review each gate or every half year, and recalculate if the assumptions change.

### 8.4 Scenario Recommendations

| Scenario | Recommendation | Reason |
|---|---|---|
| Annual shipment of tens of millions of consumer SoCs | COT | Fixed costs can be amortized, cost/differentiation/ supply chain control are important |
| Low volume, high reliability industrial/auto customized chips | ASIC turnkey | No design team required, need AEC-Q100/PPAP, supplier management is complex |
| AI startup's first chip | Hybrid/COT + design service | Retain architecture/software, leverage backend/DFT/packaging and test; avoid heavy capital investment |
| Cloud vendor's self-developed CPU/accelerator | COT/system self-developed | Large self-use scale, TCO/differentiation/supply security are prioritized |
| Communication equipment vendor's customized chip | Hybrid | Self-develop architecture/frontend, backend/manufacturing outsourced, retain Foundry contract |
| Small batch, multi-variety module factory | ASIC/ASSP | Small volume, customization is not economical, prioritize existing solutions |

### 8.5 Common Decision Errors

1. **Choosing COT to save NRE costs**: COT has higher fixed costs, team/EDA/IP/mask all need to be self-responsible.
2. **Choosing ASIC to maintain control**: ASIC mode inherently gives up some control, contracts can only alleviate, not eliminate.
3. **Ignoring mask/respin costs**: A single metal respin can eat up the entire project's profit.
4. **Underestimating the supply chain**: Long-cycle items such as substrate, packaging, testing, and capacity are not locked in advance.
5. **No exit plan**: GDS/mask/IP/second source are not clearly discussed, leading to being locked in later.
6. **No phased gate process**: Proceeding with "do and modify as you go", making it impossible to converge at the end.
7. **Organizational mismatch**: Choosing COT, but no Foundry engineering/packaging/test/ supply chain team.

## 9. Risk and Control

### 9.1 Risk Checklist

| Risk | Typical Manifestation | COT Responsibility (Typical) | ASIC Responsibility (Typical) | Mitigation | Monitoring Metrics |
|---|---|---|---|---|---|
| Requirements/Specification | Specification Drift, Ambiguity, Missing Use Cases | Customer | Customer (ASIC Company Shared Implementation) | PRD, Requirements Traceability, Change Control | Change Request Count, Requirements Coverage |
| Architecture/PPA | Performance Not Met, Power Over Budget | Customer | ASIC Company | Performance Model, Margin, Architecture Review | PPA vs Target |
| IP | Delivery Delay, Incompatibility, Bugs | Customer | ASIC Company | IP Certification, Escrow, Alternative IP | IP Readiness, Bug Count |
| Verification | Escape, Coverage Inadequacy | Customer | ASIC Company | Coverage, Formal Verification, Emulation, Post-Silicon Verification | Coverage, Bug Curve |
| Backend | Timing/DRC/IR/EM | Customer | ASIC Company | Early Floorplan, MCMM, Signoff Review | WNS/TNS, DRC Count |
| Process Yield | Low Yield, Corner Failure | Customer/Foundry | ASIC Company/Foundry | Yield Model, PCM, DFM, Ramp Plan | Wafer Yield, DPPM |
| Packaging/Substrate | Delivery Delay, Thermal, SI/PI | Customer | ASIC Company | Early Co-Design, Qualified Supplier | Delivery Delay, Thermal Resistance, Eye Diagram |
| Testing | Coverage/Testing Time/Testing Escape | Customer | ASIC Company | DFT, ATPG, Test Time Optimization | Coverage, Testing Cost, DPPM |
| Mass Production Ramp-Up | Yield Not Ramp, Capacity Insufficient | Customer | ASIC Company | Qual, SPC, Capacity Agreement | Yield, OTIF |
| Supply Chain | Supply Disruption, Price Increase, Logistics | Customer | ASIC Company | Forecast, Wafer Bank, Second Source | Lead Time, Inventory |
| Compliance | Export Control, Certification | Customer | Customer/ASIC Company | Classification, License, Legal Review | Compliance Audit |
| IP/Legal | Infringement, Ownership Dispute | Customer | Shared | FTO, Indemnity, Escrow | Claim/Dispute |
| Data Security | Customer IP Leakage | Customer | ASIC Company | NDA, Access Control, Isolation | Audit Result |
| Financial | NRE Overrun, Cash Flow | Customer | ASIC Company | Milestone, Budget Buffer | Cost vs Budget |

### 9.2 Gate Checklists

| Gate | Check Items | Pass Criteria | Responsibility |
|---|---|---|---|
| G0 Initiation | Business plan, budget, target specification, mode selection | Committee approval, funding secured | Product/Finance/CEO |
| G1 Specification Freeze | PRD, interface, compliance, cost, schedule | Requirements traceable, change process ready | Product/System Architecture |
| G2 Architecture Review | Architecture, IP, process, packaging, DFT, risk | PPA/Cost/Schedule feasibility | Chief Architect |
| G3 RTL Freeze | RTL, lint/CDC, synthesis trial, IP integration | No blockers, verification can start | Frontend Lead |
| G4 Verification Signoff | Coverage, regression, formal, Emulation | Meet signoff criteria, no high-risk bugs | DV Lead |
| G5 Tape-out Review | STA/PV/IR/EM, DFT, tapeout package, mask data | All signoffs clean, risks acceptable | Backend/Foundry Engineering |
| G6 Power-on Exit | Boot, basic functions, features, errata | Main functions available, respin decision clear | Product Engineering/Silicon Post |
| G7 Mass Production Release | Qual, test program, yield, PRQ/PPAP | Quality/yield/deliverables meet standards | Quality/Product Engineering |
| G8 Continuous Mass Production | Yield, DPPM, delivery, cost, PCN | Stable achievement, continuous improvement | Supply Chain/Quality |

### 9.3 Organizational Control Points

- **Independent Review**: Architecture, tapeout, and qual must have reviewers from outside the project team.  
- **Change Control**: Changes to specifications/RTL/GDS must go through ECO/change request, with evaluation of cost/schedule/risk.  
- **Dual Source/Backup**: Critical IP, packaging, substrate, and test capacity must have alternatives.  
- **Data Security**: Customer IP isolation, access logs, NDA, and employee departure management.  
- **Contract Terms**: GDS/mask/IP/escrow/second source/respin cap must be discussed in advance.  
- **Risk Reserve**: Mask respin, yield ramp-up, inventory, and exchange rate.  
- **Project Retrospective**: Retrospective after each gate, documenting decisions and assumptions.

## 10. Typical Scenarios

> The following is a "composite scenario" for illustrating mode selection and organizational division, not targeting any specific company.

### 10.1 High Volume Consumer SoC

**Background**: Millions of units shipped annually, cost-sensitive, with significant performance/power differentiation, and an existing complete chip team.

**Choice**: COT.

**Why**:

- Fixed costs can be amortized over high volume.
- Need to control PPA, cost, supply chain, and time-to-market.
- Self-developed architecture/software ecosystem is the source of differentiation.
- Relationship with Foundry's advanced process is a strategic asset.

**Organization**: Architecture, front-end, verification, back-end, DFT, Foundry engineering, packaging, testing, supply chain, and quality are all in place; some IPs are purchased externally, and some back-end/verification can be outsourced.

**Key Control Points**: Mask/respin budget, yield ramp-up, capacity lock-in, software readiness, cost-down roadmap.

### 10.2 AI Startup's First Chip

**Background**: Small team, first chip using advanced node, tight timeline, software/architecture is the differentiation.

**Choice**: COT + Design Services (or turnkey, depending on team and investor requirements).

**Why**:

- Retain control over architecture, software, and customer interface.
- Leverage design services' back-end/DFT/packaging/fabrication capabilities.
- Avoid building a full back-end/supply chain team from the start.
- If the team is minimal and the timeline is extremely tight, turnkey is faster, but some control is surrendered.

**Organization**: Architecture/front-end/software are self-built; back-end/DFT/verification/packaging/testing are outsourced; Foundry contract can be signed by the company itself or managed by the design service.

**Key Control Points**: IP selection, verification completeness, CoWoS/advanced packaging capacity, bring-up plan, respin funding.

### 10.3 Cloud Provider's Self-Developed Accelerator

**Background**: Large internal usage, software stack/system integration is core, and the chip is not sold externally.

**Choice**: COT/System Self-Development.

**Why**:

- The chip is part of TCO and system differentiation.
- Requires deep software-hardware synergy and workload customization.
- Supply security/long-term roadmap is more important than short-term chip gross margin.
- There is an internal system/software team that can take on full integration.

**Organization**: System architecture, chip architecture, software, compiler, etc., are self-built; back-end/DFT/packaging/some IPs can be outsourced; direct cooperation with Foundry/OSAT.

**Key Control Points**: System-level performance model, software ready, advanced packaging, long-term capacity, internal customer commitment.

### 10.4 Industrial/Automotive Tier-1 Custom Chips

**Background**: Low volume, high reliability, long lifecycle, typically without a complete chip design team, requiring AEC-Q100/PPAP.

**Choice**: ASIC turnkey.

**Why**:

- Building an in-house design/supply chain team is not cost-effective.
- The supplier must take responsibility for design execution, packaging and test, qualification, and mass production.
- The automotive/industrial quality system is complex, and ASIC companies have established processes.
- The chip is not the core differentiator of the end brand; the system/software is.

**Organization**: Customer product/system/quality team; ASIC company responsible for architecture, design, packaging and test, qualification, and PPAP.

**Key Control Points**: Specifications, functional safety, quality agreement, long-term supply, second source, EOL/LTB.

### 10.5 Hybrid Model for Communication Equipment Vendors

**Background**: Medium volume, high-speed SerDes/protocol differentiation, existing front-end team, lacking back-end/mass production capability.

**Choice**: Hybrid (customer does architecture/front-end, partner does back-end/DFT/mass production, customer retains Foundry contract).

**Why**:

- Architecture/front-end is the differentiator and must be done in-house.
- Back-end/DFT/packaging/test/mass production require scale and experience, outsourcing is more cost-effective.
- The customer retains GDS and Foundry contract to avoid full lock-in.
- The partner provides back-end/DFT/test/project management.

**Organization**: Architecture/front-end/software in-house; back-end/DFT/packaging/test/mass production by design service; customer retains Foundry/OSAT contract and GDS ownership.

**Key Control Points**: Contract boundaries, GDS ownership, tape-out responsibility, supplier coordination, progress interface.

### 10.6 Summary: Mode Selection is Not a Belief

- There is no "best" mode, only the "most suitable" mode for the current product, team, volume, and risk.
- The mode can change during the product lifecycle: use turnkey for the first chip to validate the market, then switch to COT for mass production; or start with COT + design service and gradually build in-house.
- The key is to match **responsibility, control, risk, and cost**—not the label.

## 11. Frontend and Backend EDA Full Flow: Task-Level Breakdown

> This chapter focuses on digital SoC, following the order of "RTL in, GDS out" to break down the frontend and backend into executable tasks. The custom flow for analog/mixed-signal, RF, and power ICs is explained separately in 11.6.
>
> Different companies define the boundary between "frontend/backend" differently. This chapter adopts a common division: **frontend = RTL → netlist (including synthesis, DFT preparation, gate-level verification); backend = netlist → GDS (including placement and routing, signoff, tapeout)**.
>
> Tool names are only used as category examples and do not constitute recommendations; actual implementation depends on company license, Foundry recommended flow, process deck, and tool version.
>
> This chapter discusses "tasks themselves" without distinguishing between COT/ASIC. The EDA tasks are the same in both modes, with the difference being "who executes, who signs off, and who bears the risk" (see Chapter 4).

### 11.1 Overview of the Flow

#### 11.1.1 Six Hand-Off Stages from RTL to GDS

Frontend and backend are not two departments, but two responsibilities: **the frontend transforms "intent" into a "synthesizable, verifiable, testable, and low-power-intent-clear netlist"; the backend transforms "netlist" into a "manufacturable and signoff-ready GDS."** EDA tools span both stages, but tools cannot replace judgment; each stage has clear inputs, outputs, and signoff criteria.

```mermaid
flowchart LR
  A["Spec / Architecture"] --> B["RTL Design / Integration"]
  B --> C["Lint / CDC / UPF Check"]
  C --> D["Functional Verification / Formal / Emulation"]
  D --> E["Logic Synthesis"]
  E --> F["DFT Insertion / ATPG"]
  F --> G["Floorplan / Power Plan"]
  G --> H["Placement / CTS / Routing"]
  H --> I["Extraction / STA / IR / EM / SI"]
  I --> J["DRC / LVS / DFM / Fill"]
  J --> K["GDSII / OASIS / Tapeout"]
  K --> L["Packaging / Manufacturing / Test"]
```

The six hand-offs can be summarized as:

1. **Architecture → RTL**: Pass the spec, IP, clock/reset, power intent, DFT/validation plan to the design team.  
2. **RTL → Synthesis**: RTL freeze, lint/CDC/UPF/DFT rules clean, initial SDC available.  
3. **Synthesis → Backend**: Netlist, SDC, UPF, scan DEF, QoR report complete, LEC passed.  
4. **Backend → Signoff**: GDS, SPEF, netlist, SDC, UPF consistent, initial DRC/LVS clean.  
5. **Signoff → Tapeout**: All signoff corners clean, waivers under control, tapeout data complete.  
6. **Tapeout → Packaging/Test**: Bump map, package spec, test program, ATE data handover.  

#### 11.1.2 Six Key Handoff Points

| Handover Point | Delivering Team | Receiving Team | Required Deliverables | Acceptance Criteria |
|---|---|---|---|---|
| Architecture → RTL | Architecture/System Team | Frontend/Verification/DFT | spec, IP list, SDC/UPF draft, DFT/verification plan | Architecture review passed, requirements traceable |
| RTL → Synthesis | Frontend | Synthesis/DFT | RTL, SDC, UPF, libs, floorplan | lint/CDC/UPF clean, RTL freeze |
| Synthesis → Backend | Synthesis/DFT | Backend | Netlist, SDC, UPF, scan DEF, QoR report | Timing/area/power met, LEC passed |
| Backend → Signoff | Backend | STA/PV/PI | GDS, SPEF, netlist, SDC, UPF | DRC/LVS initial clean, timing analyzable |
| Signoff → Tapeout | Signoff Team | Foundry/Mask Shop | Final GDS, layer map, job deck, signoff report | All signoff clean, waiver approved |
| Tapeout → Packaging/Test | Foundry/OSAT | Packaging/Test Team | Bump map, package spec, test program | Packaging/assembly review passed |

> The most common issue at handover points is not "data not provided," but "version inconsistency": RTL changed but SDC not updated, netlist updated but UPF still old, GDS and netlist not the same version. **Each handover point must have version number, checksum, owner, and sign-off record.**

#### 11.1.3 Key Data Formats

| Data | Format | Purpose | Main Stages |
|---|---|---|---|
| RTL | Verilog/SystemVerilog/VHDL | Design Description | Frontend |
| Timing Constraints | SDC | Clock, IO, Exceptions, Case Analysis | Frontend/Backend |
| Low Power Intent | UPF/CPF | Power Domain, Isolation, Retention | Frontend/Backend |
| Timing/Power Library | Liberty `.lib`/`.db` | Synthesis, STA, Power Analysis | Frontend/Backend |
| Physical Abstraction | LEF | Physical Information of Cells/Macros | Backend |
| Layout Data | DEF | Floorplan/Placement/Routing | Backend |
| Gate-Level Netlist | Verilog | Synthesis/Backend/Formal Equivalence | Frontend/Backend |
| Parasitic Parameters | SPEF/DSPF | Timing/Power/SI Analysis | Backend |
| Timing Annotation | SDF | Gate-Level Simulation | Backend |
| Layout | GDSII/OASIS | Tapeout | Backend |
| Circuit Netlist | CDL | LVS | Backend |
| Test Vectors | STIL/WGL | ATE Testing | DFT/Testing |
| Flip Rate | SAIF/VCD | Power/IR/EM Analysis | Frontend/Backend |
| Packaging Data | Bump Map/Package DEF/CSV | Packaging/Substrate/Assembly | Backend/Packaging |

### 11.2 Frontend Design: From RTL to Netlist

#### 11.2.1 Objectives and Boundaries of Frontend Design

The objective of frontend design is not "to finish writing RTL", but to deliver a **synthesizable, verifiable, testable, clear low-power intent, and with known timing/area/power** design baseline. The endpoint of frontend design is typically:

- RTL freeze (functionality/interface/register/clock/reset freeze).
- lint/CDC/RDC/UPF/DFT rule checks clean, or with approved waivers.
- Functional verification coverage meets target, no high-risk open bugs.
- Synthesized netlist QoR meets target, LEC passed.
- DFT insertion/ATPG ready, scan DEF ready to hand over to backend.
- Front-end signoff package (RTL, SDC, UPF, netlist, reports, waivers) complete.

#### 11.2.2 Front-end Task List

> The F/B numbers in the table below can be directly used as task numbers for the project WBS; each task should have an owner, inputs, outputs, completion criteria, and sign-off record.

| ID | Task Group | Task | Key Actions / Completion Criteria | Main Output | Primary Owner |
|---|---|---|---|---|---|
| F01 | Input | Design Input and Handoff | Confirm spec/architecture/IP/clock/reset/power/DFT/packaging; architecture review passed | spec, IP list, SDC/UPF draft, DFT/verification plan | Architecture/PM |
| F02 | Input | RTL Environment | Directory, coding standards, version control, compilation scripts, lint rules; reproducible | RTL repo, flow scripts | Frontend/CAD |
| F03 | Input | SDC Draft | Clock/generated clock, IO timing, exceptions, case analysis | SDC | Frontend/STA |
| F04 | Input | UPF Draft | Power domains, isolation, level shifter, retention, always-on | UPF | Low Power/Architecture |
| F05 | Input | DFT/Verification Plan | Scan/compression/MBIST/boundary scan, coverage target, test time | DFT plan, verification plan | DFT/DV |
| F06 | RTL | Module RTL | Functionality, interface, FSM, datapath, memory; synthesizable | RTL modules | Design |
| F07 | RTL | SoC Integration | Clock/reset, interconnect, memory map, peripherals, boot | Top RTL | SoC Integration |
| F08 | RTL | IP Integration | Adapters, register map, DFT/UPF hooks, timing models | Integrated RTL | IP/SoC |
| F09 | RTL | Low Power RTL | Clock gating, power gating, isolation, retention, level shift | RTL/UPF | Design/Low Power |
| F10 | RTL | RTL Review/Baseline | Code review, coding style, synthesizability, reset/clock | RTL baseline | Frontend Lead |
| F11 | Static Check | Lint | Syntax, width, case, FSM, latch, comb loop, synthesizability | Lint report | Frontend/CAD |
| F12 | Static Check | CDC/RDC | Synchronizers, async FIFO, handshake, reset sequencing | CDC report | Frontend/CDC |
| F13 | Static Check | DFT Rule Check | Scan-ready, clock/reset control, test points, contention | DFT report | DFT |
| F14 | Static Check | UPF Lint | Isolation/level shifter/retention/power switch | UPF report | Low Power |
| F15 | Static Check | Fix/Waiver | Fix or waive with owner/rationale | Waiver list | Frontend/Architecture |
| F16 | Verification | UVM Environment | Agents, scoreboard, reference model, VIP, coverage | TB | DV |
| F17 | Verification | Simulation/Regression | Directed/random, boot, performance, power | Regression report | DV |
| F18 | Verification | Formal/Assertion | Properties, invariants, equivalence | Formal report | DV/Formal |
| F19 | Verification | Coverage | Functional/code/assertion/FSM | Coverage report | DV |
| F20 | Verification | Emulation/FPGA | Software bring-up, performance, long tests | Emulation report | DV/Software |
| F21 | Low Power | Low Power Simulation | Power-aware simulation, isolation/retention | Low-power sim report | DV/Low Power |
| F22 | Low Power | Power Estimation | Vector-based/vectorless, early power | Power report | Low Power/Architecture |
| F23 | Synthesis | Synthesis Environment | Libraries, LEF, tech, RC, SDC, UPF; reproducible | Synthesis script | Synthesis/CAD |
| F24 | Synthesis | Constraint/Compilation | Read/elaborate/link/uniquify, compile, optimize | Netlist, reports | Synthesis |
| F25 | Synthesis/DFT | DFT Insertion | Scan/compression/MBIST/boundary scan | DFT netlist, scan DEF | DFT |
| F26 | Synthesis | Netlist QoR | Timing/area/power/DRV/fanout | QoR report | Synthesis/STA |
| F27 | Synthesis | LEC | RTL vs netlist | LEC report | Synthesis/Formal |
| F28 | DFT | ATPG | Stuck-at/transition/path delay/bridging | Patterns | DFT |
| F29 | Gate Level | GLS | Zero/unit/SDF, scan, UPF | GLS report | DV |
| F30 | Signoff | Frontend Signoff | Checklist, RTL freeze, handoff | Signoff package | Frontend Lead |

#### 11.2.3 Front-end checkpoints

- **Lint/CDC/RDC**: Zero critical findings. Every waiver needs an owner, rationale, impact analysis, and closure plan.
- **UPF**: All isolation cells, level shifters, retention elements, and power switches are accounted for. The UPF matches the RTL.
- **Verification**: Functional, code, and assertion coverage meet targets. All high-severity bugs are closed.
- **Synthesis**: WNS, TNS, area, power, design-rule violations, and fanout meet targets. LEC reports zero mismatches.
- **DFT**: Scan, MBIST, and boundary scan work. ATPG coverage, pattern count, test time, and test power meet targets.
- **Handoff**: The RTL, SDC, UPF, netlist, and scan DEF versions match and their tags are traceable.

### 11.3 Backend Design: From Netlist to GDS

#### 11.3.1 Backend Goals and Boundaries

The goal of backend is not "routing through", but to deliver a **GDS that meets timing/power/area/DFM/reliability requirements, passes all physical verification, and is ready for Foundry manufacturing**. The end point of backend is usually:

- All signoff corner STA is clean (setup/hold/recovery/removal/min pulse, etc.).
- IR/EM/SI within limits, power grid reliable.
- DRC/LVS/ANT/ERC/DFM clean, waivers under control.
- Metal/poly/OD fill, seal ring, scribe line, PCM, bump/RDL completed.
- GDSII/OASIS, layer map, job deck, signoff report complete.
- Foundry tapeout review passed, mask ordered.

#### 11.3.2 Backend Task List

| ID | Task Group | Task | Key Actions / Completion Criteria | Main Output | Primary Owner |
|---|---|---|---|---|---|
| B01 | Data Preparation | Environment/Data | LEF/lib/tech/RC/UPF/SDC/DEF; version consistency | P&R workspace | CAD/PD |
| B02 | Data Preparation | Netlist Import | netlist, constraints, UPF, library; no missing/unmapped | imported design | PD |
| B03 | Floorplan | Size/Utilization | die/core size, aspect ratio, IO, macro, channel, halo, blockage | DEF | PD |
| B04 | Floorplan | Macro/IO Placement | macro placement, pin assignment, feedthrough, channel | floorplan | PD |
| B05 | Power | Power Plan | rings, stripes, rails, via, power switch | power grid | PD/PI |
| B06 | Placement | Global/Detailed Placement | global, detailed, legalization; congestion/timing | placed DEF | PD |
| B07 | Placement | Optimization | timing/area/power, useful skew, buffer | optimized DEF | PD/STA |
| B08 | CTS | Clock Tree | skew, latency, insertion delay, clock gating | CTS DEF | PD/STA |
| B09 | CTS | Post-CTS Optimization | setup/hold, DRC, power | optimized DEF | PD/STA |
| B10 | Routing | Global/Detailed Routing | global, track, detailed, via; DRC/congestion | routed DEF | PD |
| B11 | Routing | Post-Route Optimization | timing, SI, power, DRC | routed DEF | PD/STA |
| B12 | Extraction | RC Extraction | RC, SPEF, corners | SPEF | PD/STA |
| B13 | STA | Multi-mode Multi-corner | MCMM, setup/hold, recovery/removal, min pulse, clock gating | STA report | STA |
| B14 | Power Integrity | IR/EM | static/dynamic IR, vectorless/vector-based, EM, self-heat | IR/EM report | PI |
| B15 | Signal Integrity | SI | crosstalk, noise, glitch, delay | SI report | SI/STA |
| B16 | PV | DRC | run/debug/fix/waiver | DRC report | PV |
| B17 | PV | LVS | netlist vs layout | LVS report | PV |
| B18 | PV | ANT/ERC | antenna, ERC, ESD | reports | PV |
| B19 | DFM | DFM | density, CMP, litho, via | DFM report | PV/DFM |
| B20 | Fill | Metal/poly/OD Fill | density target | filled GDS | PD/PV |
| B21 | Finishing | Chip Finishing | seal ring, scribe, PCM, alignment, chip ID, pad, bump, RDL | final GDS | PD/Foundry |
| B22 | Low Power Signoff | UPF Consistency | isolation/level shifter/retention/power switch consistent with netlist/layout | UPF signoff report | Low Power/PV |
| B23 | Signoff | Final STA/PV | final netlist/GDS consistency, all corners | signoff reports | STA/PV |
| B24 | Tapeout | GDS/Data | GDSII/OASIS, layer map, job deck; MRC/OPC usually done by Foundry/Mask shop | tapeout package | PD/Foundry |
| B25 | Packaging | Package Handoff | bump map, substrate, SI/PI, thermal | package data | Package/Thermal |

#### 11.3.3 Backend Key Checkpoints

- **Floorplan**: Utilization, macro halo, channel, pin density, and power grid reservation are reasonable.
- **Placement**: Congestion, cell density, timing, power; do not leave all issues to routing.
- **CTS**: Skew, latency, insertion delay, clock power; useful skew must have constraints and verification.
- **Routing**: DRC, timing, SI, antenna; do not adopt a "fix it at the last minute" mindset.
- **STA**: Corner/mode completeness, exception constraints are reasonable, OCV/AOCV/POCV, CRPR settings are correct.
- **PV**: DRC/LVS/ANT/ERC/DFM are all clean; waivers must be traceable.
- **Fill/Finishing**: Density, seal ring, scribe, PCM, bump/RDL comply with Foundry rules.
- **Tapeout**: Layer map, job deck, GDS version, checksum are consistent; responsibility for MRC/OPC is clear.
- **Low Power**: UPF is consistent with netlist/layout, isolation/retention/power switch checks are passed.

### 11.4 Cross-Stage Flow: DFT, Low Power, Timing Convergence, ECO

#### 11.4.1 DFT Flow

DFT is not an "afterthought" in the backend, but a process that should be involved from the architecture stage:

1. **DFT Architecture**: scan, compression, MBIST, LBIST, boundary scan, test points, analog test, chiplet test.  
2. **DFT Rules**: scan-ready, clock/reset controllable, no contention, no combo loop, test mode accessible.  
3. **DFT Insertion**: scan stitching, compression, MBIST, boundary scan; generate DFT netlist/scan DEF.  
4. **ATPG**: stuck-at, transition, path delay, bridging; coverage, pattern count, test time, test power.  
5. **GLS**: gate-level simulation with SDF/scan/UPF; check X, timing, scan shift/capture.  
6. **ATE Handover**: STIL/WGL, test protocol, probe card/load board, test program.  

> Common pitfalls in DFT: coverage meets target but test time is too long, scan shift power consumption is too high leading to IR drop, clock/reset not controllable in test mode, MBIST conflicts with scan, ATE format incompatibility.  

#### 11.4.2 Low Power Flow  

Low power is a closed-loop of "intent + implementation + verification" across front-end and back-end:

1. **Architecture**: power domain, DVFS, always-on, power gating, retention strategy.  
2. **RTL/UPF**: isolation, level shifter, retention register, power switch; UPF is synchronized with RTL.  
3. **Static Check**: UPF lint, isolation/level shifter integrity, power switch control.  
4. **Simulation**: power-aware simulation, verifying isolation/retention/power-up/down sequences.  
5. **Implementation**: synthesis/P&R identifies power domain, inserts isolation/level shifter/retention, checks UPF consistency.  
6. **Signoff**: UPF static/dynamic check, IR/EM, power consumption, thermal.  

> Common pitfalls in low power: UPF not synchronized with RTL, isolation not properly inserted, retention save/recover sequence error, power switch surge, DVFS switching timing.  

#### 11.4.3 Timing Convergence Flow  

Timing convergence is the main loop of backend design:  

1. **Constraints**: clock, generated clock, IO, exceptions, case analysis, MCMM.  
2. **Analysis**: setup/hold, recovery/removal, min pulse, clock gating, SI.  
3. **Optimization**: buffer, gate sizing, useful skew, VT swap, layer assignment, placement/routing adjustment.  
4. **ECO**: post-route ECO, metal-only ECO, spare cell, FIB.  
5. **Signoff**: all corners clean, WNS/TNS/WHS/THS meet requirements, waiver is under control.

> Common pitfalls in timing convergence: incomplete constraints, misuse of false path/multicycle, incorrect OCV/CRPR settings, no re-optimization after CTS, SI not back-annotated, and no rerun of PV after ECO.

#### 11.4.4 ECO Process

ECO (Engineering Change Order) is an inevitable "change control" in chip design:

| ECO Type | Trigger | Implementation | Verification |
|---|---|---|---|
| Functional ECO | Functional bug, specification change | RTL modification, netlist modification, spare cell | LEC, simulation, STA |
| Timing ECO | Timing not converged | gate sizing, buffer, useful skew, VT swap | STA, SI, PV |
| Metal-only ECO | Only metal layer can be modified | spare cell, metal layer modification | LEC, STA, PV |
| Post-silicon ECO | Bug after silicon | software workaround, FIB, metal respin | post-silicon verification, reliability |

> The core of ECO is not "changing quickly," but "changing in a controlled manner": each ECO should have an ID, reason, impact scope, verification plan, and sign-off person; after modification, LEC/STA/PV must be rerun, and it is not acceptable to only look at one report.

### 11.5 Toolchain Map

| Stage | Tool Category | Representative Tools (Examples) |
|---|---|---|
| RTL Editing/Browsing | Editor/Code Intelligence | VS Code, Vim, Emacs, Verdi |
| Lint | RTL Lint | Synopsys SpyGlass, Real Intent Ascent Lint, Siemens EDA Questa Series |
| CDC/RDC | CDC Check | Synopsys SpyGlass CDC, Real Intent Meridian CDC, Cadence JasperGold CDC |
| Simulation | Digital Simulation | Synopsys VCS, Cadence Xcelium, Siemens EDA Questa, Verilator |
| Formal | Formal Verification | Synopsys VC Formal, Cadence JasperGold, Siemens EDA Questa Formal |
| Coverage/Debug | Coverage and Waveform | Synopsys Verdi, Cadence IMC, Siemens EDA Visualizer |
| Emulation | Hardware Emulation | Synopsys ZeBu, Cadence Palladium, Siemens EDA Veloce |
| FPGA Prototype | Prototype Verification | Synopsys HAPS, Cadence Protium |
| Synthesis | Logic Synthesis | Synopsys Design Compiler/Fusion Compiler, Cadence Genus, Siemens EDA Precision RTL |
| DFT/ATPG | DFT | Synopsys TestMAX/DFTMAX, Cadence Modus, Siemens EDA Tessent |
| P&R | Placement and Routing | Synopsys IC Compiler II/Fusion Compiler, Cadence Innovus, Siemens EDA Aprisa |
| STA | Static Timing | Synopsys PrimeTime, Cadence Tempus, OpenSTA |
| Parasitic Extraction | RC Extraction | Synopsys StarRC, Cadence Quantus, Siemens EDA xACT |
| IR/EM | Power Integrity | Ansys RedHawk-SC, Cadence Voltus, Synopsys PrimePower, Siemens EDA PowerPro |
| PV | Physical Verification | Siemens EDA Calibre, Synopsys IC Validator, Cadence Pegasus |
| DFM/Fill | DFM/Filling | Siemens EDA Calibre DFM/YieldEnhancer, Synopsys IC Validator, Cadence Pegasus |
| Tapeout | Layout Viewing/Data Preparation | KLayout, Calibre, P&R Tool Built-in Writer |
| Packaging/Board Level | Packaging/Signal/Thermal | Cadence Allegro/Sigrity, Ansys HFSS/Icepak, Siemens EDA HyperLynx |
| AMS | Analog/Mixed-Signal | Cadence Virtuoso, Synopsys Custom Compiler, Synopsys HSPICE, Cadence Spectre, Siemens EDA AFS |
| Version/Regression/Scheduling | Design Management/CI/Scheduling | Git, Perforce, Jenkins, GitLab CI, LSF/Slurm |

Toolchain selection is not "the newer the better," but rather "matching with the foundry deck, IP models, and team experience." Advanced nodes typically use Foundry-certified tool versions and flow; tool upgrades require regression and cannot directly change versions in production projects.

Open-source tools (Verilator, Yosys, OpenROAD, KLayout, OpenSTA, Magic, ngspice) are suitable for teaching, prototyping, and small-scale design, but cannot directly replace signoff flow for advanced nodes; before use, confirm that the process deck, models, and signoff standards are supported.

### 11.6 Analog/Mixed-Signal (AMS) and Custom Layout Flow

Digital front-end/back-end is "standard cell + automatic placement and routing"; analog/mixed-signal is "schematic + manual layout + SPICE," and both are integrated at the top level through LEF/GDS/CDL/Verilog-A/timing model/UPF interfaces.

| ID | Task | Key Actions / Completion Criteria | Main Output | Primary Owner |
|---|---|---|---|---|
| M01 | Schematic | schematic capture, symbol, parameters, hierarchy | schematic | AMS Design |
| M02 | Circuit Simulation | DC/AC/transient/noise, corner, Monte Carlo | simulation report | AMS Design |
| M03 | Layout | matching, symmetry, guard ring, shield, dummy | GDS | Layout |
| M04 | Physical Verification | DRC/LVS/ANT/ERC | reports | PV |
| M05 | Parasitic Extraction | PEX, RC, corner | SPEF/DSPF | AMS |
| M06 | Post-layout Simulation | post-layout simulation, corner/MC | report | AMS |
| M07 | Reliability | EM/IR/self-heat, ESD, latch-up | reports | AMS/PV |
| M08 | Hardening | abstract, LEF, GDS, CDL, timing model | library | AMS |
| M09 | Integration | digital/AMS boundary, Verilog-A/behavioral, UPF | top-level | SoC |
| M10 | AMS Signoff | spec, corner, reliability, model correlation | signoff | AMS lead |

> Common pitfalls in AMS: model and silicon mismatch, insufficient corner coverage, layout parasitics leading to post-layout simulation failure, ESD/latch-up rework, voltage domain/timing mismatch between digital and AMS interfaces.

### 11.7 Roles, Metrics, and Signoff

#### 11.7.1 Role Division

| Role | Main Responsibilities | Key Deliverables | Signoff Points |
|---|---|---|---|
| RTL Design | RTL, integration, lint/CDC, low power RTL | RTL, integration specification | RTL freeze |
| DV | Verification plan, TB, coverage, formal, Emulation | Verification report, coverage | DV signoff |
| DFT | DFT architecture, scan/MBIST, ATPG, GLS | DFT netlist, patterns | DFT signoff |
| Synthesis | Synthesis environment, constraints, netlist, QoR, LEC | Netlist, QoR report | Netlist handoff |
| PD | Floorplan, placement, CTS, routing | DEF, GDS | GDS handoff |
| STA | Constraints, MCMM, timing analysis, ECO | STA report | STA signoff |
| PV | DRC/LVS/ANT/ERC/DFM | PV report | PV signoff |
| PI/SI | Power grid, IR/EM, SI | PI/SI report | Power signoff |
| Package | Bump, substrate, thermal, SI/PI | Package data | Package review |
| CAD | Flow, license, regression, data management | Flow, infrastructure | Flow signoff |
| Foundry | PDK, deck, tapeout review | Tapeout approval | Mask release |

#### 11.7.2 Key Metrics

| Metric | Target | Main Phase |
|---|---|---|
| Lint/CDC critical | 0, or with approved waiver | Frontend |
| Functional/Code/Assertion Coverage | Achieve project target | Verification |
| WNS/TNS | ≥ 0 (as per project definition) | Synthesis/STA |
| DRC | 0 | PV |
| LVS | Clean | PV |
| ANT/ERC | Clean | PV |
| IR drop | Below project/Foundry limit | PI |
| EM | Below limit | PI |
| Area/Utilization | Achieve target | PD |
| Power | Achieve budget | Frontend/Backend |
| Regression runtime | Within acceptable range | CAD |

#### 11.7.3 Signoff Checklist

- RTL freeze tag, lint/CDC/UPF/DFT waiver list.
- Verification coverage report, bug closure records.
- Synthesis netlist QoR, LEC report.
- DFT coverage, pattern, test time, test power.
- STA all corner/mode report, WNS/TNS/WHS/THS.
- IR/EM/SI report, power grid check.
- UPF consistency/low power signoff report.
- DRC/LVS/ANT/ERC/DFM report, waiver list.
- Fill/finishing check, seal ring/scribe/PCM/bump.
- GDS/layer map/job deck/checksum, Foundry review record.

### 11.8 Impact of Advanced Nodes and Chiplet on the Flow

- **MCMM and OCV**: Increased corner/mode count, more complex AOCV/POCV, CRPR, and derate settings; STA runtime and signoff cost increase.
- **Multi-patterning**: More complex rules for coloring, SADP/SAQP, via pillar, and EUV layers; more iterations for DRC/DFM/OPC.
- **EM/IR/self-heat**: Higher current density on advanced nodes, tighter power grid and EM margin; dynamic IR/EM analysis becomes a mandatory signoff item.
- **RC extraction/fill**: More significant parasitic effects, fill impact on timing/SI needs to be back-annotated; density/CMP rules are stricter.
- **Chiplet/3DIC**: Die-to-die interface (UCIe), KGD, package-aware STA, thermal, warpage, TSV/hybrid bonding entering the design flow; packaging and testing become system-level issues.
- **Testing**: Chiplet requires die-level test, interconnect test, system-level test; test coverage and KGD cost increase.

> The flow for advanced nodes is not "scaling up the mature node flow", but "adding a whole set of signoff dimensions": more corners, more decks, more data, and more cross-team collaboration. Fabless companies need stronger CAD/Foundry engineering/signoff teams.

### 11.9 Task Allocation for Fabless: In-House, Outsourcing, and Suppliers

Even though they are all Fabless, task allocation can vary significantly:

| Task Group | Typical In-House | Typical Outsourcing/Supplier | Management Points |
|---|---|---|---|
| Architecture/Specification | Product/System Architecture | Consultant/Design Service | Requirements Freeze, Change Control |
| Frontend RTL/Integration | Digital Frontend | Design Service/Outsourcing Team | Code Standards, IP Integration, Versioning |
| Verification | DV Team | Verification Service/Emulation Lab | Coverage, Regression, Bug Closure |
| DFT | DFT Team | Design Service/DFT Expert | Coverage, Test Time, ATE |
| Synthesis | Synthesis Team | Design Service | Constraints, QoR, LEC |
| Backend P&R | PD Team | Design Service | Floorplan, CTS, Routing, STA |
| STA/PV/PI | Signoff Team | Design Service/Consultant | Corner, Deck, Waiver |
| Foundry Engineering | Foundry Engineering Team | Foundry/Consultant | PDK, Tape-out, Yield |
| Packaging/Test | Packaging/Test Team | OSAT/Substrate Factory | Bump, Substrate, Thermal, Test Program |
| Mass Production/Supply Chain | Supply Chain Team | OSAT/Distributor | Forecast, Inventory, PCN |

> This table represents "typical division of labor," not absolute. For COT products, the company can outsource backend/DFT/STA, but must retain GDS signoff, Foundry contract, and ultimate responsibility; ASIC companies can outsource part of verification/backend, but are responsible for customer delivery overall; startups can outsource a lot of execution, but cannot fully outsource architecture/software/supplier selection.

> **Outsourcing is execution, not signoff responsibility.**

### 11.10 One-Page Checklist

| Stage | Must Complete | Pass Criteria |
|---|---|---|
| Architecture/Specification | spec, IP list, SDC/UPF draft, DFT/verification plan | Architecture review passed |
| RTL | RTL freeze, lint/CDC/UPF/DFT checks | 0 critical or approved waiver |
| Verification | UVM/formal/emulation, coverage | Coverage meets target, no high-risk bugs |
| Synthesis | Netlist, QoR, LEC | Timing/area/power meet requirements, LEC clean |
| DFT | Scan/MBIST, ATPG, GLS | Coverage/pattern/test time meet requirements |
| Floorplan/Power | Size, macro, power grid | Utilization/IR/EM margin reasonable |
| Placement/CTS | Placement, CTS, optimization | Congestion/timing/skew meet requirements |
| Routing | Global/detailed routing, post-route optimization | DRC/timing/SI first pass clean |
| Signoff | STA/IR/EM/SI/PV/DFM/UPF | All corners clean, waivers under control |
| Tapeout | GDS/layer map/job deck | Foundry review passed, mask order placed |

> This table can serve as the "minimum check list" for project weekly meetings/gate reviews; the actual signoff checklist is based on the company flow and Foundry requirements.

## 12. Glossary

### Business Models

- **Fabless**: Does not own a foundry, engages in chip definition, design, and sales, with manufacturing/testing outsourced.
- **Foundry**: Pure foundry, manufacturing chips for customers without taking responsibility for customer design functions.
- **IDM**: A semiconductor company that integrates design, manufacturing, and packaging/test.
- **Fab-lite**: Retains some manufacturing/testing capabilities, with advanced nodes outsourced.
- **COT (Customer Owned Technology)**: A model where the customer owns the technology definition, design data, and supply chain sovereignty, directly interfacing with the foundry; it was also previously referred to as Customer Owned Tooling.
- **ASIC (Model)**: In this document, refers to a non-COT model where a third-party ASIC company is responsible for the custom chip design/deliverables.
- **ASSP**: Application-Specific Standard Product, a standardized chip targeted at specific applications and sold to multiple customers.
- **Turnkey**: A supplier delivers a complete solution, allowing the customer to "specify requirements and obtain the chip."
- **NRE**: Non-Recurring Engineering, one-time engineering development cost.
- **Royalty**: A licensing fee paid based on sales volume or revenue.
- **MPW/Shuttle**: Multi-Project Wafer, multiple designs share a set of masks, reducing the cost of prototyping.
- **Design win**: A customer selects a particular chip for use in its product/platform.

### Design

- **IP**: Reusable design modules (processor, interface, memory, analog, etc.).
- **VIP**: Verification IP, models/components used for verification.
- **EDA**: Electronic Design Automation, electronic design automation tools.
- **RTL**: Register Transfer Level, register transfer level design description.
- **GDSII/OASIS**: Layout data formats, input for tape-out.
- **PDK**: Process Design Kit, process design kit (design rules, models, libraries, etc.).
- **DFT**: Design for Test, testability design.
- **ATPG**: Automatic Test Pattern Generation, automatic test pattern generation.
- **MBIST/LBIST**: Memory/Logic Built-In Self-Test, built-in self-test.
- **STA**: Static Timing Analysis, static timing analysis.
- **DRC/LVS**: Design Rule Check / Layout Versus Schematic, design rule check / layout versus schematic consistency check.
- **EM/IR**: Electromigration / IR Drop, electromigration / voltage drop.
- **UPF**: Unified Power Format, unified power format for low power intent description.
- **CDC/RDC**: Clock/Reset Domain Crossing, clock/reset domain crossing.
- **NoC**: Network on Chip, network on chip.
- **PHY**: Physical Layer, physical layer interface circuit.
- **SerDes**: Serializer/Deserializer, high-speed serial interface.

### Manufacturing/Package and Test

- **Tapeout**: Deliver GDS to mask/Foundry, initiate tape-out.
- **Mask**: Photomask, the master template of the chip layout.
- **Wafer**: Silicon wafer.
- **WAT/PCM**: Wafer Acceptance Test / Process Control Monitor, wafer acceptance / process control testing.
- **CP**: Chip Probing, wafer testing/wafer sort.
- **FT**: Final Test, final testing after packaging.
- **OSAT**: Outsourced Semiconductor Assembly and Test, packaging and testing outsourcing.
- **Bump**: Chip bump, flip chip / advanced packaging interconnect.
- **FCBGA**: Flip Chip Ball Grid Array, flip chip ball grid array packaging.
- **CoWoS**: Chip-on-Wafer-on-Substrate, TSMC's 2.5D advanced packaging.
- **Chiplet**: Split a large chip into multiple small dies, connected via advanced packaging interconnect.
- **UCIe**: Universal Chiplet Interconnect Express, die-to-die interconnect standard.
- **Yield**: Yield, good parts / total parts.
- **Bin**: Categorize by frequency / power consumption / functionality.
- **KGD**: Known Good Die, known good die.

### Product and quality

- **NPI**: New Product Introduction, New Product Introduction.
- **PRQ**: Production Release Qualification, Production Release Qualification.
- **Qualification**: Reliability/Quality Certification.
- **AEC-Q100**: Automotive IC Reliability Certification Standard.
- **PPAP**: Production Part Approval Process, Production Part Approval Process for the Automotive Industry.
- **PCN**: Product Change Notification, Product Change Notification.
- **RMA**: Return Merchandise Authorization, Return Merchandise Authorization.
- **EOL/LTB**: End of Life / Last Time Buy, End of Life / Last Time Buy.
- **DPPM**: Defective Parts Per Million, Defective Parts Per Million.
- **CoC**: Certificate of Conformance, Certificate of Conformance.

## Appendix A: Full Process Deliverables List

| Stage | Key Deliverables | Acceptance Criteria |
|---|---|---|
| S0 Business Case | Business plan, target specification, budget, mode selection | Market/cost/risk assumptions are traceable, committee approval |
| S1 Product Definition | PRD, system specification, interface specification, compliance matrix | Requirements are traceable, change process is ready |
| S2 Architecture | Architecture specification, IP list, performance model, floorplan, cost model | PPA/cost/schedule feasibility, risks have contingency plans |
| S3 Frontend | RTL, integration specification, register specification, lint/CDC report, synthesis trial | RTL frozen, no blockers |
| S4 Verification | Verification plan, coverage, regression, DFT specification, software version | Signoff standards achieved, key scenarios covered |
| S5 Backend | GDS, STA/PV/IR/EM report, tapeout package, mask data | Signoff clean, tapeout review passed |
| S6 Enablement/NPI | Packaging specification, test program, qual plan, supply plan | NPI readiness, long-term items locked |
| S7 Tape-out/Bring-up | First silicon, bring-up report, feature data, errata, yield report | Main functions available, respin decision clear |
| S8 Certification/Scaling | Qual report, test program release, yield dashboard, PRQ/PPAP | Quality/yield/deliverables meet targets |
| S9 Mass Production/Deliverables | Delivered chips, CoC, PCN, RMA/8D, EOL notice | Stable supply, customer satisfaction |

## Appendix B: Mode Selection Scoring Table Template

| Dimension | Weight | COT Score (1–5) | ASIC Score (1–5) | COT Weighted | ASIC Weighted | Notes |
|---|---|---|---|---|---|---|
| Annual Shipments/Lifecycle Revenue | 25% |  |  |  |  |  |
| Silicon Differentiation | 15% |  |  |  |  |  |
| Team Capability | 15% |  |  |  |  |  |
| Time-to-Market | 10% |  |  |  |  |  |
| Process/IP | 10% |  |  |  |  |  |
| Supply Chain Control | 10% |  |  |  |  |  |
| Capital/Risk | 10% |  |  |  |  |  |
| Compliance/Customer Requirements | 5% |  |  |  |  |  |
| **Total** | **100%** |  |  |  |  |  |

**Scoring Notes**:

- 1 point = The mode is clearly disadvantageous; 3 points = Neutral; 5 points = Clearly advantageous.
- Weighted score = Weight × Score.
- If the weighted total scores of COT and ASIC differ by less than 10%, it is recommended to consider a hybrid mode or phased decision-making (first turnkey, then COT for mass production).
- A one-vote veto is applied to "must-have" items (such as GDS ownership, supply chain security, compliance).

## Appendix C: References

- [ASIC to COT: knowing your outsourcing options](https://www.design-reuse.com/article/57453-asic-to-cot-knowing-your-outsourcing-options/), EE Times, 2002 (reprinted by Design & Reuse). The article provides classic definitions of COT and ASIC, outsourcing boundaries, and selection strategies.
- [JEDEC](https://www.jedec.org/): Standards related to packaging, reliability, and testing.
- [AEC Council](https://www.aecouncil.com/): Automotive IC certification standards such as AEC-Q100.
- [UCIe Consortium](https://www.uciexpress.org/): Chiplet die-to-die interconnect standards.

> Note: The company names in this document are only used as examples of industry roles and do not constitute a complete list. They also do not imply that these companies only engage in a single business activity. Specific business models, process nodes, and product roadmaps should be based on the publicly available information of each company.

---

**End of Document**
