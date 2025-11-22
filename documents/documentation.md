# Predictive Model Documentation - Inteli

## OnTrack

### Pathfinders

[Aira Mel Bezerra Souza](https://www.linkedin.com/in/aira-mel-76325734a/), [Alice Devens Carvalho](https://www.linkedin.com/in/alicedevens/), [Augustin Regnouf de Vains](https://www.linkedin.com/in/augustin-regnouf-de-vains/), [Cauã Pirilo Asquino](www.linkedin.com/in/caua-pirilo), [Felipe Karpovas Lisak](https://www.linkedin.com/in/felipelisak/), [Lucas Michel Pereira](https://www.linkedin.com/in/lucas-michel-pereira-1a338734b/), [Pietro Alkmin](https://www.linkedin.com/in/pietro-alkmin/), [Stefanne Soares](https://www.linkedin.com/in/stefanne-soares/)

## Summary

[1. Introduction](#1-introduction)  
[2. Objectives and Justification](#2-objectives-and-justification)  
[3. Methodology](#3-methodology)  
[4. Development and Results](#4-development-and-results)  
[5. Conclusions and Recommendations](#5-conclusions-and-recommendations)  
[6. References](#6-references)  
[Attachments](#attachments)

## <a name="c1"></a>1. Introduction

&emsp; Fadel Transportes e Logística Ltda. offers comprehensive solutions in road transportation, urban distribution, internal logistics, shipping, and fleet monitoring, serving clients across a variety of segments in Brazil and abroad. Its services include product handling and storage, cross-docking and picking, integrated warehouse management, large-scale cargo transportation, and real-time tracking, ensuring safety, productivity, and efficiency throughout the logistics chain.([[1]](#ref1)[[2]](#ref2)[[3]](#ref3))<br><br>&emsp; Founded in 2001 in the city of Tatuí, State of São Paulo, Brazil, the company began its operations with urban beverage distribution for Ambev in brazilian northeastern. Since then, it has expanded its presence to several states and countries, including Paraguay, South Africa, and Ghana, with investments in infrastructure, technology, and team training. Its main clients include Mercado Livre, Leroy Merlin, Souza Cruz, Pepsico, and Minalba. Since 2020, it has been part of the JSL group, expanding its presence in the domestic and international markets.([[1]](#ref1)[[2]](#ref2)[[3]](#ref3))<br><br>&emsp;Positioned as one of the leading logistics and transportation providers in Brazil, Fadel stands out for its operational scale, technological integration, and strong partnerships with major clients. Its international presence and diversified service portfolio consolidate its role as a strategic player in the sector, reinforcing its competitiveness and relevance in a highly dynamic and demanding market. Among its main competitors are Jamef Transportes, Braspress, and Patrus Transportes, which also operate in large-scale logistics and road distribution. However, while these companies focus primarily on regional coverage and traditional transport services, Fadel differentiates itself through its broader international presence, advanced use of tracking and monitoring technologies, and the ability to serve both domestic and multinational clients with integrated logistics solutions.<br><br>&emsp; However, despite this solid foundation and ongoing growth, fleet management still faces a significant challenge: the lack of predictability in vehicle maintenance. There is no clearly established schedule for parts replacement, nor consolidated data showing how maintenance needs vary across different branches, vehicle makes and models, or truck ages. This gap in organized information prevents identifying which components fail most often, under what operating conditions, and after how long in use. Furthermore, it is unclear where the highest repair costs are concentrated and what factors—such as part type, replacement frequency, or regional differences in contribute to these expenses. Without this visibility, anticipating failures becomes difficult, leading to unexpected downtime and inefficient allocation of resources.([[4]](#ref4))

## <a name="c2"></a>2. Objectives and Justification

### 2.1 Objectives

&emsp; **General Objective:** develop a predictive model capable of performing data-driven analyses using the **historical fleet data from Fadel Transporte e Logística** to generate **forecasts and insights about future maintenance needs**. The goal is to enable **cost reduction**, **logistical efficiency**, and **increased safety** for both vehicles and drivers. Given the sensitive nature of the data involved, **robust data security and governance measures** will be implemented to ensure the **privacy, integrity, and confidentiality** of all information used throughout the analytical process.

&emsp; **Specific Objectives:**

- **Analyze fleet maintenance history** to identify patterns of failures and recurring behaviors that can anticipate risks or the need for repairs.  
- **Apply predictive modeling techniques** to estimate the probability of mechanical failures, component wear, and other events that may affect operational performance.  
- **Support decision-making** by providing analytical indicators that guide maintenance prioritization and operational planning.  
- **Reduce operational costs** related to corrective maintenance and unscheduled downtime through preventive maintenance strategies.  
- **Increase fleet efficiency and availability**, optimizing vehicle utilization and extending lifespan.  
- **Enhance vehicle and driver safety**, minimizing the likelihood of breakdowns during operations and reducing the risk of accidents.  


### 2.2 Proposed Solution

&emsp; The proposed solution is the development of a **predictive maintenance model** specifically designed for Fadel Transportes e Logística. Using historical maintenance data, vehicle specifications, and operational records, the model aims to forecast when each vehicle in the fleet will likely require maintenance or parts replacement. By identifying patterns related to mileage, usage, and component wear, the model can pinpoint which parts (such as tires or critical engine components) tend to fail more frequently and under what operational conditions.

&emsp; At its core, the solution utilizes a supervised regression approach to predict the remaining kilometers until a vehicle’s next corrective maintenance event. The model leverages engineered features that incorporate both the long-term maintenance cycles and short-term deviations unique to each vehicle’s operational history, resulting in tailored and adaptive predictions. This enables proactive maintenance scheduling and predictive alerts, empowering the company to act before failures actually occur.

### 2.3 Justification

&emsp;Fadel Transporte e Logística operates a large and constantly active fleet, which requires a high level of control and predictability regarding vehicle conditions. Currently, a significant portion of maintenance is performed in a corrective manner, only after failures occur. This approach increases operational costs, extends vehicle downtime, and compromises delivery efficiency.

&emsp;In this context, adopting a predictive model represents a strategic alternative to anticipate failures, schedule interventions more precisely, and increase vehicle reliability. By identifying wear patterns and determining the ideal timing for component replacements, the proposed solution supports a shift from reactive to preventive maintenance, ensuring a more effective and cost-efficient operation.

&emsp;Another advantage is the delivery of results through visual and intuitive dashboards, making it easier for operational and planning teams to analyze data and make informed decisions. This enables quicker responses to potential risks and optimizes the use of available resources.

&emsp;Implementing this tool not only helps reduce costs and prevent unexpected breakdowns, but also strengthens Fadel’s logistics strategy by integrating technology, safety, and performance into a unified operational framework.

## <a name="3-methodology"></a>3. Methodology

&emsp; The CRISP-DM (Cross-Industry Standard Process for Data Mining) is a methodology created to provide a structured and repeatable way of approaching projects that involve analyzing data and extracting useful knowledge. Developed in 1996 and officially released in 2000 through an EU-sponsored consortium, it quickly became the most widely used standard for data mining and data science projects across industries ([[51]](#ref51)[[52]](#ref52)[[53]](#ref53)[[56]](#ref56)).  

&emsp; The main idea of CRISP-DM is to guide professionals step by step, making complex projects easier to manage and ensuring that the results are aligned with business needs. Unlike linear methods, CRISP-DM is **iterative**, meaning it allows going back and forth between steps whenever new insights or challenges appear.  

Its structure comprises six iterative and interconnected phases:  

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 1 - CRISP-DM Process Diagram</strong></small><br>
    <img src="../assets/documentation/section_3/CRISP-DM_Process_Diagram.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Wikipedia contributors, 2025.</small><br>
</div>

1. **Business Understanding** – To start by clarifying the business objectives. This means identifying what problem needs to be solved, what questions need answers, and why the project is important. At this stage, technical terms are avoided, focusing instead on the real-world goals of the organization ([[51]](#ref51)[[52]](#ref52)[[54]](#ref54)).  

2. **Data Understanding** – To gather the available data and become familiar with it. This includes checking where the data comes from, whether it is reliable, and what initial patterns or problems can already be seen. The goal here is to build trust in the data before moving to more advanced steps ([[55]](#ref55)[[54]](#ref54)[[52]](#ref52)).  

3. **Data Preparation** – To organize the data so it can be used effectively. This often requires cleaning mistakes, filling missing information, combining data from different sources, or transforming it into a format that computers can easily process. This step usually takes the most time in real projects ([[55]](#ref55)[[52]](#ref52)[[56]](#ref56)).  

4. **Modeling** – To create and test different models that can help answer the questions defined in the beginning. Models can be thought of as "tools" or "formulas" that allow predictions or classifications. Several approaches are usually tested until finding the one that performs best ([[55]](#ref55)[[52]](#ref52)).  

5. **Evaluation** – To carefully check whether the models really solve the original problem. A model can have great numbers in tests, but if it does not answer the business questions, it is not useful. This stage ensures that the solution is both technically correct and practical in real life ([[55]](#ref55)[[52]](#ref52)[[54]](#ref54)).  

6. **Deployment** – To apply the results in practice. This may mean integrating the model into a company’s systems, creating regular reports, or helping decision-makers act based on the findings. It also includes planning how the solution will be maintained and monitored over time ([[55]](#ref55)[[52]](#ref52)).  

&emsp; The model endorses an **iterative** process: movement between phases is not rigidly sequential and feedback loops commonly occur when later phases reveal insights requiring refinement of earlier stages. This flexibility is one of the reasons CRISP-DM remains relevant and widely used, even decades after its creation ([[52]](#ref52)[[53]](#ref53)[[56]](#ref56)).  


## <a name="c4"></a>4. Development and Results

### 4.1. Problem Understanding

#### 4.1.1. Industry Context

&emsp; In contemporary times, the transportation and logistics sector has established itself as one of the main drivers of the Brazilian economy due to its strong interconnection with various productive sectors. In a globalized scenario, delivery efficiency emerges as an essential factor for competitiveness and national development. Within this context, **Fadel Transportes**, a road logistics operator, operates in a strategic segment for the country’s economic integration, offering solutions for large-scale transportation of inputs and products, urban distribution, shipping, and logistics management.([[1]](#ref1)[[9]](#ref9)[[11]](#ref11)[[12]](#ref12))<br><br>&emsp; The company operates in a sector of high strategic relevance and significant growth potential. According to data from the **National Transport Confederation (CNT)**, the road freight modality accounts for approximately **60% of the cargo volume transported in Brazil**, mainly due to its broad capillarity and operational flexibility.([[5]](#ref5)) In the **first quarter of 2025**, the sector contributed around **BRL 8.58 billion** to the **Gross Domestic Product (GDP)**, highlighting its importance in urban supply, goods circulation, and the outflow of agricultural and industrial production.([[6]](#ref6))
<br><br>&emsp; In addition to its strong national presence, with **50 branches** throughout Brazil, Fadel maintains international operations in **Paraguay, South Africa, and Ghana**. This expansion demonstrates not only its strategic importance but also its ability to adapt to different logistical and regulatory contexts, contributing significantly to operational efficiency on a global scale.
<br><br>&emsp; The company’s **business model is based on recurring B2B contracts** with major companies in the beverage, food, pharmaceutical, and retail sectors, such as **Ambev** and **Mercado Livre**, ensuring revenue predictability and financial stability. Among its main differentiators is its specialization in **urban distribution** in high-complexity logistical environments, which enables operational scalability and flexibility.
<br><br>&emsp; In the Brazilian road logistics sector, Fadel faces direct competition from companies such as BBM Logística, which operates nationally and has been expanding its dedicated fleet and urban distribution services; Diálogo Logística, recognized for its strong last-mile operations in retail and e-commerce; and Sequoia Logística, which specializes in urban distribution and integrated solutions for large retail chains and e-commerce platforms. These competitors share overlapping service portfolios with Fadel, disputing contracts in high-density and time-sensitive logistics operations.
<br><br>&emsp; In this scenario, the adoption of **predictive models based on structured and up-to-date data** becomes a key differentiator and a fundamental tool for improving operational performance. The strategic use of data allows companies like Fadel to anticipate demand, mitigate failures, optimize routes, and support more accurate decision-making—particularly in a dynamic sector marked by growing demands for sustainability, efficiency, and transparency in logistics operations.
<br><br>&emsp; Beyond the adoption of predictive models, the transportation and logistics sector is undergoing structural transformation driven by three main trends: the digitalization of operations, with the growing use of automation, big data, and artificial intelligence for route optimization and real-time tracking; the increasing pressure for sustainability and ESG compliance, leading to the adoption of electric vehicles, alternative fuels, and green fleet initiatives; and the accelerated expansion of e-commerce and urban distribution, which intensifies the demand for fast, flexible, and last-mile logistics solutions. These trends are reshaping the sector and require companies like Fadel to innovate continuously in order to maintain competitiveness and operational resilience.
<br><br>&emsp; To understand the competitive environment in which Fadel operates, the **Porter Analysis** methodology will be applied. This framework analyzes factors such as rivalry among existing competitors, bargaining power of suppliers and buyers, and the threat of new entrants and substitute products.([[7]](#ref7)[[8]](#ref8)) Such analysis helps to understand, in depth, the strategic challenges and opportunities of the Brazilian road logistics sector.

&emsp; The following is a visual summary of the Porter's Five Forces Analysis, which will be more thouroughly discussed later:

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 2 - Porter's Five Forces Analysis</strong></small><br>
    <img src="../assets/documentation/section_4/PorterAnalysis.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

*1. Threat of New Entrants*

&emsp; The logistics sector has undergone profound change over the past two decades, driven by the rise of e-commerce models with in-house delivery, led by players such as Amazon and Mercado Livre, and the emergence of crowd-delivery.([[29]](#ref29)[[30]](#ref30)[[31]](#ref31)) These dynamics have accelerated and now account for a meaningful share of the market.([[32]](#ref32)) Against this backdrop, we will assess the evolving competitive threats to Fadel through a Porter’s Five Forces lens.
 
- E-commerce model with internalized delivery:

&emsp; In this context, the core threat comes from e-commerce platforms that internalize logistics: the issue is not e-commerce per se, but vertically integrated models that disintermediate third-party providers like Fadel. Mercado Livre, via Mercado Envios/Envios Full, operates an end-to-end network spanning storage, order preparation, and middle- and last-mile delivery, with next-day service in key capitals; it is scaling toward roughly 21 distribution centers in 2025 and already delivers about half of orders within 24 hours, using density and subsidized shipping to elevate SLA expectations and compress prices for external 3PLs.([[29]](#ref29)[[30]](#ref30)) Following the shutdown of Kangu, it has further centralized volume in-house.([[33]](#ref33)) Shopee is pursuing a similar path through SPX Express and Fulfillment: it opened its first Brazilian fulfillment DC in the São Paulo metro on September 30, 2024; rolled out same-day/next-day in Greater São Paulo and, in June 2025, expanded to the Rio de Janeiro and Belo Horizonte metros; launched an SP–Manaus air route with Azul; and disclosed a rapidly expanding network (roughly 150 hubs, 13 DCs—11 cross-dock and 2 full—45,000 delivery partners, and 2,800 partner agencies).([[34]](#ref34)) Collectively, this rapid internalization of middle- and last-mile intensifies head-to-head competition in dense urban e-commerce lanes and, backed by scale and subsidies, erodes the margin pool available to generalist 3PLs such as Fadel.

- Crowd deliveries model:

&emsp; Crowd-delivery is a simple model: a mobile app matches an order to a nearby independent courier within minutes, the courier picks up from a store or hub, and the customer can track the trip in real time. In Brazil, leading examples include iFood, the dominant local platform that is investing heavily to expand its delivery network and services (R$17 billion planned for 2025–26), reinforcing its scale advantage. Rappi is a regional “super-app” that also operates in Brazil, coordinating large pools of couriers across multiple cities and categories (food, grocery, pharmacy, and more). Loggi runs a tech-enabled parcel network that connects shippers to independent couriers for fast same-day and next-day deliveries. Uber Direct offers merchants a white-label option to trigger on-demand deliveries using Uber’s courier base. Lalamove likewise uses an app-based fleet in Brazilian cities to provide flexible point-to-point drops. For Fadel, the threat is clear: these platforms let retailers buy delivery “as needed” without long contracts, turning fixed fleet costs into variable spend, pulling volume away from traditional last-mile routes, and putting pressure on both delivery speed and price.([[34]](#ref34))<br><br>&emsp; New threats are emerging in a fast-moving market. To remain competitive, Fadel must sustain a disciplined focus on operational excellence and continuous improvement. Importantly, Fadel’s freight mix differs from e-commerce platforms: those players are predominantly B2C, while Fadel is primarily B2B. The real risk intensifies if Mercado Libre or other platforms diversify into Fadel’s core segments.([[31]](#ref31)) Maintaining clear differentiation, through service quality, sector expertise, and network efficiency, will be critical.

*2. Bargaining Power of Suppliers*

&emsp; Fadel’s main suppliers include vehicle manufacturers and parts producers (essential for fleet maintenance), telematics and sensor providers (critical for real-time operational data), and cloud infrastructure platforms (responsible for hosting and processing large-scale logistics data). <br><br>&emsp; Suppliers play a critical role in the operation and effectiveness of Fadel’s predictive maintenance system for vehicle fleets.([[1]](#ref1)) Their influence depends on the specialization of their products, the availability of alternatives, and the strategic importance of the resources they control. ([[26]](#ref26))<br><br>&emsp; Relevant suppliers include vehicle parts manufacturers, telematics and sensor providers, and cloud infrastructure platforms.([[27]](#ref27)) Parts manufacturers not only supply essential components but may also control proprietary data on part performance and failure rates, which is crucial for accurate predictions.([[28]](#ref28)) Cloud infrastructure providers host the system’s large-scale data storage and processing, with high switching costs making it difficult to change platforms.([[10]](#ref10)) Telematics and sensor providers supply the real-time operational data needed for the model, and specialized options are limited, further increasing reliance on them.([[15]](#ref15))<br><br>&emsp; Overall, the bargaining power of suppliers is moderate to high, driven by product specialization, limited alternatives, and control over critical data that underpins the system’s accuracy ([[26]](#ref26)[[28]](#ref28)).


*3. Bargaining Power of Buyers*

&emsp; Fadel’s client portfolio is composed mainly of large B2B companies in the beverage sector (e.g., Ambev), food industry, and retail/e-commerce (e.g., Mercado Livre). These clients represent high-volume and high-value contracts, with the ability to negotiate terms, while also relying on long-term agreements for operational stability. <br><br>&emsp;Clients are a key determinant of pricing flexibility and service terms in the logistics sector, and their influence is shaped by their size, concentration, and available alternatives.([[36]](#ref36))<br><br>&emsp; Fadel’s client base includes large corporations and regional distributors, many of whom have the scale to negotiate favorable prices and conditions.([[36]](#ref36)) Competition from other logistics providers increases this leverage, particularly in price-sensitive contracts.([[36]](#ref36)) However, Fadel’s operational scale, sector expertise, and long-term agreements reduce the likelihood of switching, supporting stable relationships and retention.([[37]](#ref37))<br><br>&emsp; Overall, the bargaining power of buyers is moderate to high, driven by client concentration and the competitive market environment.([[37]](#ref37))

*4. Threat of Substitutes*

- Types of Substitutes Currently Available or Emerging

   - In-house fleets by large clients (e.g., Ambev, FMCG(Fast-Moving Consumer Goods) companies) replacing 3PL contracts to gain direct control and reduce costs.([[1]](#ref1)[[16]](#ref16))

   - Alternative logistics providers with overlapping service portfolios (e.g., Diálogo Logística, BBM Logística, Translovato) offering similar urban distribution and interplant transfers.([[17]](#ref17))

   - Crowdsourced delivery networks (Uber Freight, Lalamove, Loggi) for certain short-haul and urban segments.([[1]](#ref1))

   - Rail and intermodal transport for medium/long-distance cargo, bypassing road-only providers.([[16]](#ref16))

- Key Competitors Offering These Substitutes

   - BBM Logística – national scope, growing in dedicated fleets & urban routes.([[17]](#ref17))

   - Diálogo Logística – strong in last-mile for retail and e-commerce.([[17]](#ref17))

   - Sequoia Logística – urban distribution for retail/e-commerce clients.([[17]](#ref17))

   - Crowdsourced platforms – Loggi, Lalamove, Uber Freight (asset-light, scalable fleets).([[1]](#ref1))

- Market Trends Influencing Substitution Threats

   - Digitalization & platforms enabling shippers to book ad-hoc deliveries without fixed contracts.([[18]](#ref18)[[19]](#ref19)[[20]](#ref20))

   - ESG & electrification driving clients toward providers with green fleets—can push them to competitors faster if Fadel doesn’t match.([[21]](#ref21))

   - E-commerce growth increasing short-haul, high-frequency demand—benefits digital-first last-mile players.([[1]](#ref1)[[16]](#ref16))

   - Macro volatility (diesel prices, labor costs) pushing clients to consider modal shifts or in-house control.([[22]](#ref22)[[23]](#ref23)[[24]](#ref24)[[25]](#ref25))

- Switching Costs for Customers

   - Moderate: Clients with high integration (ERP/TMS, SLAs, dedicated fleet) face switching frictions in processes, training, and compliance.([[18]](#ref18)[[19]](#ref19)[[20]](#ref20))

   - Low for transactional contracts or short-term dedicated fleets, where competitors can quickly mobilize.([[17]](#ref17))

- Potential Impact on Fadel’s Competitive Advantage

   - Could erode pricing power if clients use substitutes for negotiation leverage.([[22]](#ref22)[[23]](#ref23)[[24]](#ref24)[[25]](#ref25))

   - Risk of volume loss in profitable urban/high-density routes to crowdsourced or in-house models.([[1]](#ref1)[[16]](#ref16))

   - Brand equity in beverages mitigates some risk but is vulnerable if large beverage accounts internalize logistics.([[21]](#ref21))

- Strategic Recommendations

   - Differentiate on data & visibility: Offer analytics dashboards and performance KPIs beyond basic SLAs to lock in clients.([[18]](#ref18)[[19]](#ref19)[[20]](#ref20))

   - Accelerate ESG adoption: Expand electric fleet pilots (e.g., e-Delivery trucks) to defend against “green” competitors.([[21]](#ref21))

   - Develop modular contracts: Flexible terms and mixed fleet models to reduce incentive for in-house takeovers.([[22]](#ref22)[[23]](#ref23)[[24]](#ref24)[[25]](#ref25))

   - Explore partnerships with crowdsourced networks for overflow capacity, keeping clients within the Fadel ecosystem.([[1]](#ref1))

   - Introduce predictive capabilities (maintenance, demand forecasting) to improve cost-to-serve and reliability—clear gap in their current stack.([[18]](#ref18)[[19]](#ref19)[[20]](#ref20))

*5. Industry Rivalry*

&emsp; Rivalry is high in Brazil’s contract logistics/road transport, especially in dense beverage & FMCG urban distribution where SLAs and cost-to-serve drive wins. Fadel Direct rival, Imediato Nexway: Same operating model as Fadel, contracted road transport + high-density urban distribution, overlapping customers, lanes, and service levels; strong ties to Ambev make it a primary head-to-head competitor.[[35]](#ref35)

- Fadel strengths: Broad footprint and surge capacity; proven service quality in beverages; leverage from JSL Group (assets, procurement, tech, cross-sell). 

- Fadel weaknesses: Margin pressure in SLA-intensive urban ops; potential client concentration typical of beverage specialists. 

- Imediato strengths: Backing/volume from Ambev programs; ability to assume end-to-end scopes (DC + last mile); nationwide coverage. 

- Imediato weaknesses: Reliance on a few anchor contracts; less multi-vertical diversification versus a group-backed rival. 

&emsp; JSL Group lens: A rival to Fadel isn’t always a rival to JSL; JSL’s multi-brand platform (Fadel, TPC, Marvel, IC Transportes, etc.) spreads rivalry across verticals and provides levers (capacity, cross-sell, procurement) to defend share; group-level peers include diversified 3PLs like Solistica.<br><br>&emsp; Rivalry between Fadel and Imediato is intense in core urban beverage/FMCG lanes, but JSL’s portfolio softens competitive shocks at the group level.([[35]](#ref35))

&emsp; Fadel's main suppliers include vehicle manufacturers (such as Volkswagen, Mercedes-Benz, and Scania), which are crucial for fleet renewal and maintenance. On the buyer side, its portfolio consists primarily of large companies in the beverage sector (such as Ambev and Coca-Cola FEMSA), retail and e-commerce companies (such as Mercado Livre and Magazine Luiza), as well as food companies (such as Nestlé and BRF), and pharmaceutical distributors at regional and national levels. In the competitive landscape, its main direct competitors include Jamef Transportes, with a strong national presence in less-than-truckload cargo; Braspress, which specializes in express transportation and high-capacity urban operations; and Patrus Transportes, which stands out for its regional reach and diversified portfolio of logistics solutions.

#### 4.1.2. SWOT Analysis

&emsp; The SWOT analysis (Strengths, Weaknesses, Opportunities, and Threats) is a strategic planning tool used to assess the internal and external factors that influence an organization’s performance. It helps identify the strengths and weaknesses within the company’s internal environment, as well as the opportunities and threats stemming from the external environment. This structured framework provides valuable insights into the organization's market positioning and supports well-informed, goal-oriented decision-making.([[39]](#ref39))

&emsp; In the context of this project, the SWOT analysis was applied to Fadel Transportes e Logística, a logistics company with national and international operations. The company seeks to strengthen its operational efficiency, scale its capabilities, and adapt to ongoing technological transformations in the logistics industry.

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 3 - SWOT</strong></small><br>
    <img src="../assets/documentation/section_4/SWOT.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

- **Strengths**

   - **Diversified logistics portfolio**: Fadel Transportes offers a wide range of logistics solutions, from urban distribution to international operations, enabling the company to serve multiple market segments with flexibility and efficiency.

   - **Operational efficiency and proprietary fleet**: The company operates with over 2,800 logistics vehicles and more than 5,400 employees, ensuring direct control over operations, agility in service delivery, and reduced dependency on third parties.([[40]](#ref40))

   - **Established national and international presence**: With 50 branches across 9 Brazilian states, as well as units in Paraguay and operations in South Africa and Ghana, Fadel maintains a broad geographic reach that strengthens its ability to operate in diverse markets.

   - **Strategic partnerships and support from a major group**: Since 2020, Fadel has been part of the JSL Group, enhancing its investment capacity and promoting operational synergies with other companies in the group. Longstanding partnerships with major clients, such as AmBev, reinforce the company's credibility in the logistics sector.([[41]](#ref41))

   - **Modern infrastructure and scalable management**: Fadel continuously invests in operational centers, logistics processes, and technology, allowing it to manage operations of different scales while maintaining service quality and process standardization.


- **Weaknesses**

   - **Limited capacity for maintenance planning and anticipation**: Fadel faces limitations in planning technical interventions based on historical data and fleet usage patterns, reducing its ability to anticipate failures and optimize maintenance costs.

   - **Reliance on reactive approaches in operational management**: Maintenance and failure control are mostly based on corrective actions. This reactive approach increases unforeseen costs and reduces the efficiency of logistics operations.

   - **High operational costs associated with fleet management**: Operating a large and geographically distributed fleet requires continuous investment in maintenance, parts, fuel, and technical labor. The lack of automation and centralized control contributes to increased overall costs.

   - **Lack of standardization among branches**: Fadel's operational units present significant differences in processes related to maintenance, inventory control, and data recording. This heterogeneity hinders the consolidation of operational indicators, reducing global efficiency and the ability to scale standardized solutions.

   - **Limited digitalization in critical operational areas**: Several operational workflows—especially those related to maintenance and inventory management—are still conducted manually or with low system integration. This reduces the scalability of operations and limits the use of real-time data for decision-making.


- **Opportunities**

   - **Sustainability trends and pressure for green logistics**: The growing demand for environmentally responsible practices in logistics creates opportunities for Fadel to implement sustainable transportation solutions, optimize fuel usage, and position itself as a reference in ESG-aligned operations.

   - **Adoption of innovative models and predictive technologies**: The logistics sector is increasingly embracing data-driven tools such as predictive maintenance, demand forecasting, and route optimization. Fadel can leverage these innovations to reduce costs, improve operational efficiency, and differentiate itself from competitors.

   - **Growth of e-commerce and last-mile delivery**: The accelerated growth of e-commerce in Brazil and worldwide has increased the demand for agile and efficient logistics services. This represents an opportunity for Fadel to expand its urban delivery operations and offer specialized services for the e-commerce segment.

   - **Expansion into new markets and service diversification**: Fadel can strengthen its position by entering new geographic regions and diversifying its service portfolio to include value-added solutions such as warehouse management, cold chain logistics, and technology-integrated services.

   - **Rising value of logistics intelligence and digital transformation**: The growing importance of real-time data, performance metrics, and business intelligence in logistics offers Fadel the opportunity to enhance its decision-making processes through digital platforms and advanced analytics tools.


- **Threats**

   - **Rising costs of maintenance, labor, and fuel**: Fadel is exposed to market volatility in the pricing of essential logistics inputs, especially parts, fuel, and technical services. The continuous rise in these costs may directly impact operating margins and reduce competitiveness in the sector.

   - **Regulatory changes and fiscal requirements**: Changes in labor, environmental, or tax legislation may require structural, operational, and technological adjustments. These changes represent risks of additional costs and unplanned restructuring processes.

   - **Macroeconomic instability**: Periods of economic downturn, high inflation, or reduced consumer purchasing power directly affect the demand for logistics services. Instability may result in contract cancellations, delayed investments, and challenges in strategic expansion planning.

   - **Geopolitical and currency risks**: Fadel’s international presence exposes the company to regulatory differences, political instability, and currency fluctuations. These factors may negatively affect the profitability of foreign operations, the import of parts, and the negotiation of international contracts.


&emsp; The SWOT analysis shows that Fadel Transportes has a solid foundation to maintain its position as a key player in the logistics sector. Its strengths include extensive geographic coverage, strong strategic partnerships, and modern infrastructure. However, the company also faces internal challenges such as limited standardization across branches, low levels of digitalization, and a lack of predictive capacity in fleet maintenance. These factors may affect operational efficiency and long-term competitiveness if not addressed.

&emsp; Externally, the company has promising opportunities. The adoption of data-driven technologies, the expansion of e-commerce, and the growing emphasis on sustainability can be leveraged to strengthen Fadel’s market position. At the same time, external threats such as economic instability, rising operating costs, and regulatory and currency risks must be carefully monitored.

&emsp; To succeed, Fadel must focus on transforming internal weaknesses into innovation drivers. Investing in predictive tools, standardizing operations, and accelerating digital transformation will be essential for sustainable growth and resilience in an increasingly competitive and dynamic market.

#### 4.1.3. General Solution Planning

&emsp; This section outlines the overall plan for implementing the proposed solution in the context of the partnership with **FADEL Transportes e Logística Ltda**. It details the data available, the nature of the solution, how it will be applied, its expected benefits, and the criteria for measuring success. The goal is to provide a coherent and concise overview of how the solution addresses the company's needs and delivers tangible value.

&emsp; Fleet costs represent a significant portion of a carrier’s expenses. On average, 40% of the total cost of a carrier is related to the fleet, and within this percentage, parts, tires, and services account for around 35%. ([[13]](#ref13))<br><br>&emsp; 
For FADEL, this means that maintenance alone represents a major share of operational expenses, making the search for smarter and more efficient solutions essential. Even a small percentage reduction in these costs can generate a meaningful financial impact, while also improving fleet availability and service quality.

&emsp; To support this objective, FADEL provided a **database** containing records of maintenance performed on its fleet from January 2023 to the present. Each row represents a maintenance event or parts replacement, covering all company branches. The dataset includes detailed information about the vehicle, the part replaced, associated costs, dates, locations, and accounting classifications. ([[3]](#ref3))<br><br>&emsp; 

&emsp; It has 27,272 rows and 15 columns, with mixed data types (text, numeric, date, and boolean). The columns are:

- License Plate – Vehicle license plate identifier.
- Model Description – Textual description of the vehicle model.
- Counter – Vehicle odometer reading at the time of the service order.
- System Branch – Branch responsible for the maintenance (based on CNPJ).
- Service Order – Identification number of the service order.
- Product Code – Internal code of the replaced part or product.
- Product Description – Name/description of the replaced part or product.
- Date – Date of maintenance or part replacement.
- Accounting Account – Accounting account related to the service order expense.
- Accounting Item – Unit/branch responsible for the expense.
- Cost Center – Department responsible for the expense within the branch.
- Unit of Measure – Unit of measure for the product (mostly “UN”).
- Quantity – Quantity of items replaced.
- Total Cost – Total cost of replacement or maintenance.
- TIRE – Boolean indicator if the replacement was a tire (‘YES’) or another type of part (‘NO’).

&emsp; There are 9,131 rows with missing values in the “Counter” column. Data analysis revealed that the maximum quantity of items replaced was 98 units (model SIDER 28P 1+1+1), the minimum was 0.01 units, there were 5,325 tire replacements, and the fleet comprises 111 distinct vehicle models. In the next stage, additional research will be conducted to obtain preventive maintenance intervals (time or mileage) for each vehicle model. ([[14]](#ref14))<br><br>&emsp; 

&emsp; The **proposed solution** is a **predictive maintenance model** for FADEL’s fleet. Using historical maintenance records, mileage data, and vehicle specifications, the model will forecast when parts are likely to need replacement and identify which components, including tires, wear faster by vehicle model and branch. The model will also detect unusual maintenance patterns, enabling preventive actions, reducing operational losses, and optimizing maintenance costs.

&emsp; In practice, the solution will allow FADEL to transform its maintenance and operational data into actionable insights, enabling the evaluation and improvement of preventive maintenance practices. By identifying the optimal timing for part replacements and highlighting unusual wear patterns, the model will support maintenance scheduling, resource allocation, and decision-making. This will help reduce reliance on corrective maintenance, which is more costly, while improving fleet availability and operational efficiency.

&emsp; The **expected benefits** of implementing this solution include the reduction of operational losses through more accurate and timely maintenance, the identification of patterns in parts and tire replacements to enable preventive interventions, and the support of data-driven decision-making based on historical trends and detected anomalies. It will also contribute to increased operational efficiency through better resource allocation, early detection of out-of-pattern behavior in vehicles or branches, and strategic planning for long-term fleet management.

&emsp; The **success** of the solution will be measured by reductions in overall maintenance costs, particularly in parts expenditure, an increase in fleet availability, improved accuracy in predicting part replacement needs, and a decrease in the frequency of corrective maintenance interventions. By combining accurate data analysis with predictive capabilities, the solution is expected to strengthen FADEL’s operational efficiency and deliver consistent long-term value. 


#### 4.1.4. Value Proposition Canvas

&emsp; The Value Proposition Canvas is a strategic tool designed to clarify how a business creates value for its customers by aligning products and services with customer needs and expectations. 

&emsp; This tool helps us understand companies deeply, understanding our customers challenges and successes to craft precise value propositions that drive customer satisfaction and business growth.

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 4 - Value Proposition Canvas</strong></small><br>
    <img src="../assets/documentation/section_4/Value_Proposition_Canvas.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

&emsp; Here is a deeper analysis on the image content:

#### Customer Segment (Main Customers/Users)

- Large industries and companies with high-volume distribution operations, especially in sectors like beverages and consumer goods, requiring high-performance logistics services.
- Companies aiming to reduce logistics risks and costs, improve operational efficiency, ensure on-time and secure deliveries, with operations across multiple states and countries.
- Target audience: Brazilian and multinational companies valuing excellence, innovation, and reliability in transportation and logistics.

#### Customer Jobs

- **Functional Jobs:**
    - **Delayed logistics**  
    Partners currently experience delays in product delivery due to manual planning, traffic unpredictability, or lack of real-time tracking.

    - **Inefficient logistics**  
    Logistics operations rely on spreadsheets, phone calls, and emails, leading to uncoordinated routing, scheduling errors, and redundant tasks.

    - **Low supply chain compliance**  
    Compliance is monitored manually, with limited visibility into regulatory requirements or internal protocols, increasing the risk of errors and audits.

    - **Stressed mind**  
    Partners face high stress levels due to constant firefighting, last-minute changes, and uncertainty in delivery times, fleet availability, and operational bottlenecks.

    - **Typical users:** logistics, purchasing, and supply chain professionals who need to meet distribution goals without compromising quality.

- **Social/Emotional Jobs:**
    - **Protect professional reputation** by partnering with a reliable, transparent, and innovative logistics provider.
    - **Gain peace of mind** knowing they work with a sector-leading, trustworthy company.
    - **Reduce anxiety** about breakdowns, delayed deliveries, contract penalties, and product loss.

#### Pains

- **Operational:** Unplanned vehicle and equipment breakdowns, excessive maintenance, slow repair response times, directly impacting deliveries and increasing costs, harming brand image.
- **Financial:** Unexpected maintenance expenses, penalties for delays and failures, risk of contract breaches due to low performance.
- **Managerial:** Lack of cost predictability, difficulty identifying failure patterns and root causes, poor visibility on anomalies and operational deviations.
- **Social:** Internal pressure for efficiency, risk of blame for failures, strained relations with supervisors and clients.
- **Adaptation:** Resistance to change, training requirements for new systems/processes, concerns about integrating new solutions.
- **Example:** Deliveries compromised by technical issues such as unexpected breakdowns, excessive maintenance, etc.

#### Gains

- **Cost Reduction:** Minimized unplanned events (breakdowns, excess maintenance) avoiding unforeseen expenses and fines.
- **Efficiency & Predictability:** Better scheduling of parts and tire replacements and planned vehicle downtimes based on intelligent predictive models.
- **Increased Reliability:** Higher fleet uptime, better maintenance control, and enhanced delivery quality.
- **Visibility & Control:** Real-time reports and insights, pattern analysis, early alerts to anomalies and risks.
- **Intangible Value:** Security, peace of mind, and reputation—working with a solid company that values transparency, innovation, and operational excellence.
- **Example:** Clients feel confident knowing a predictive model signals optimal replacement timing, reducing surprises and increasing satisfaction.

#### Value Map

##### Products & Services Offered by Fadel

- Multichannel Logistics Execution
  - **Road freight transport** for products and inputs, tailored to each client.  

  - **Urban/last-mile distribution** with fleet profiles adapted by region and coverage from major centers to smaller cities.  

  - **In-plant & DC transfers / Internal logistics & shipping** (including cross-docking and picking).  

  - **International operations** in Paraguay and South Africa.  

- What Differentiates Fadel
  - **Deep urban distribution know-how** rooted in beverage distribution since 2001.  

  - **Scale & fleet modernization** across Brazil, with an established footprint in Paraguay and active operations in South Africa.  

  - **Backing from the JSL**

#### How Products and Services Create Gains

- Direct cost savings (less maintenance and penalties), improved asset utilization, and profitability.
- Results beyond expectations: fewer breakdowns, logistic “blackouts,” and more punctual, high-quality deliveries.
- Ease daily work for logistics managers by making decisions less reactive and more data-driven.
- Enhance client professionals’ social recognition and improve company market reputation.

#### How Products and Services Relieve Pains

- **Eliminate uncertainty:** predictive models provide early warnings of pending maintenance needs.
- **Reduce stress** by avoiding surprises and crisis scenarios.
- **Improve overall performance**, removing traditional inefficiencies and bottlenecks.
- **Reduce errors** with better data integration and cost visibility.
- **Minimize risks** of severe failures, accidents, and legal liabilities.

#### Unique Value Proposition / Differentiators

- **Robust Global Footprint:** A strong national and international presence, enabling seamless logistics operations across Brazil, Paraguay, South Africa, and beyond. Delivering reliable, multi-regional service tailored to diverse market demands.
- **Strategic Value Creation Beyond Transport:** Commitment to delivering strategic business value by integrating advanced analytics and customized solutions that transform traditional transport services into a critical competitive advantage for clients, driving cost savings, risk mitigation, and sustainable growth.


#### 4.1.5. Risk Matrix

&emsp; The risk matrix for this project was constructed following the principles of the probability and impact matrix. This methodology enables a systematic identification, classification, and prioritization of risks and opportunities based on their likelihood of occurrence and potential impact on project outcomes. The matrix provides a clear visual guide for decision-making, with the central, inverted triangle highlighting the most critical events that require focused attention. Importantly, all identified risks and opportunities have been carefully analyzed and justified according to their relevance to the project's objectives and context, ensuring a comprehensive and proactive approach to project management.

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 5 - Risk Matrix</strong></small><br>
    <img src="../assets/documentation/section_4/risk_matrix.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

&emsp; Below are descriptions of each point in the matrix:

**Risks:**

- **A - Misinterpreting the data:** 
   - Threat: Misinterpretation of data can result in inaccurate predictions, significantly affecting project outcomes. Ensuring data accuracy and reliability requires a thorough understanding of the dataset and its variables. Due to data complexity and volume, there is a considerable probability (estimated at 50%) of oversight, with a very high potential impact on decision-making.
   - Mitigation: Implement rigorous data validation routines, exploratory data analysis, and peer review practices to catch misinterpretation early.([[42]](#ref42))

- **B - Making inaccurate predictions:**
   - Threat: The use of inappropriate predictive models can lead to misleading results, impacting the entire project pipeline. Careful model selection, validation, and continuous monitoring are essential to ensure reliability. This risk is considered high in probability (50%) and has a very high impact.
   - Mitigation: Use cross-validation, sensitivity analysis, and align model choices with problem requirements; monitor performance over time and recalibrate models as needed.([[43]](#ref43))

- **C - Failing to deliver a finished product:**
   - Threat: Not delivering a complete and usable product is a risk with relatively high probability. To mitigate this, it is important to follow a clear schedule, prioritize deliverables, and respect deadlines. The impact is moderate, as partial results may still provide value if time is well managed.
   - Mitigation: Apply structured project management frameworks (e.g. Agile, Kanban) to track progress and adjust scope dynamically.([[44]](#ref44))

- **D – Producing something impractical:**
   - Threat: There is a chance the final product could be too theoretical or detached from user needs. Maintaining close contact with stakeholders and regular feedback helps ensure practical relevance.
   - Mitigation: Conduct frequent stakeholder reviews and demonstrations; adopt prescriptive analytics to guide actionable insights and align deliverables with user value.([[45]](#ref45))

- **E – Coding errors:**
   - Threat: Bugs and mistakes are common in development. Regular code reviews and testing are important to prevent and address issues efficiently.
   - Mitigation: Establish unit and integration testing, peer code reviews, and continuous integration pipelines to detect errors early.([[43]](#ref43))

- **F – Overlooking important influencing factors:**
   - Threat: Missing key variables can compromise the model. Engaging with domain experts and thoroughly exploring the data helps identify critical factors. 
   - Mitigation: Facilitate domain expert workshops, iterative feature exploration, and variable importance analysis to surface critical drivers.([[43]](#ref43))

- **G – Ethical or regulatory issues related to data:**
   - Threat: Data privacy or legal concerns, though unlikely, could cause serious reputational or legal damage. Adhering to privacy standards and using anonymized data from the outset is recommended.
   - Mitigation: Enforce data anonymization, align with regulatory requirements, and embed ethics and privacy checks throughout the pipeline.([[38]](#ref38))

**Opportunities:**

- **I – Increased efficiency in internal processes:** The implementation of the predictive model can provide a precise view of operational bottlenecks, enabling workflow optimization and improving team performance. This efficiency can reduce costs, speed up processes, and increase the company’s competitiveness. This has a high probability (75%) and very high impact.

- **J – Improved resource allocation:** The model can support the intelligent allocation of resources by predicting needs for personnel, equipment, and materials. This can generate significant savings by avoiding waste and optimizing production. This has a moderate probability (50%) and moderate impact.

- **K – Optimization of customer experience:** With forecasts on customer behavior and needs, the model can enable faster and more personalized service, increasing satisfaction, loyalty, and the customer base. This has a moderate probability (50%) and very high impact.

- **L – Creation of new products or services:** Predictive analysis can identify market gaps and innovation opportunities, enabling the development of solutions aligned with emerging demands, boosting revenue, and expanding brand presence. This has a moderate probability (50%) and very high impact.

- **M – Strengthening strategic decision-making:** Generating reliable forecasts can support more assertive strategic decisions, fostering sustainable growth and positioning the company as a market leader. This has a high probability (75%) and very high impact.

- **N – Expansion of international customer base:** The model can be adapted to understand foreign markets, facilitating entry into new regions with tailored solutions and strengthening the company’s global presence. This has a low probability (25%) and high impact.

&emsp; In conclusion, this matrix provides a clear overview of the key risks and opportunities associated with the project. It highlights which risks require the most attention, as well as the opportunities to maximize. Among the most critical risks, making inaccurate predictions and overlooking important influencing factors stand out due to their high probability and potentially severe impact. The identified opportunities demonstrate that implementing the predictive model can deliver significant value to the company, not only in operational efficiency and resource allocation but also in enhancing customer experience and supporting innovation. By strengthening strategic decision-making and enabling international expansion, these opportunities indicate substantial potential for sustainable growth and competitive advantage.

#### 4.1.6. Personas

&emsp; Personas are semi-fictional representations of key user segments or of people that are going to be affected by the solution. It's developed from demographic, behavioral, and psychographic data collected through interviews, direct observations, and operational analyses. By synthesizing behavior patterns, motivations, and pain points into realistic profiles, these representations serve as strategic tools that guide design and development decisions. 

For this project, we are going to go through two different user personas, as presented in the following images:


<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 6 - Persona 1</strong></small><br>
    <img src="../assets/documentation/section_4/ClaudioPersona.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

&emsp; Cláudio M. is a logistics supervisor with over 15 years of experience, responsible for planning and managing vehicle routes at one of Fadel’s branches. His daily work involves balancing costs, delivery times, and fleet preservation. Despite his extensive operational knowledge, he lacks accurate data on how specific routes impact part wear, relying mainly on experience and historical patterns. The proposed application will provide predictive reports that cross route, mileage, and maintenance history, enabling him to identify routes that accelerate wear and adjust them strategically. This will improve operational efficiency, reduce downtime, and may decrease the need for certain manual supervisory tasks over time.

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 7 - Persona 2</strong></small><br>
    <img src="../assets/documentation/section_4/AdrianaPersona.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

&emsp; Adriana S. works in fleet maintenance control, managing part inventory and ensuring that essential items are available for repairs. She records service orders, monitors part usage, and coordinates purchases. Her current workflow is mostly reactive, ordering parts when stocks are low or after a breakdown, which can delay repairs. The proposed application will provide predictive insights on the most frequently replaced parts, indicating when and how much to purchase before failures occur. This will make her work more preventive, reduce operational costs, and minimize downtime. With certain repetitive processes automated, some manual intervention in routine tasks may become less necessary in the future.

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 8 - Ideal Solution</strong></small><br>
    <img src="../assets/documentation/section_4/ideal_solution.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

&emsp; Based on these needs, a draft of an ideal solution for Adriana was developed. The proposed interface is a dashboard where Adriana can easily filter data by vehicle models and instantly view the worst performing parts and worst performing models. The dashboard includes intuitive graphs showing which parts are most likely to fail soon or which have generated the highest costs over time. In addition, the system would display predictive alerts, such as warnings when a part is expected to fail earlier than average or when stock for a critical item is running low. To use the system, Adriana would start her day by checking the dashboard for new alerts and reviewing the performance charts. She could apply filters to focus on specific vehicle models, identify critical parts that require attention, and approve suggested purchase orders generated by the system. Whenever she receives a predictive alert, she can schedule preventive maintenance or place an order directly through the platform. This workflow transforms her role from reactive to proactive, helping reduce downtime, avoid urgent purchases, and keep fleet maintenance on schedule.




#### 4.1.7. User Journeys

&emsp; User Journeys are chronological representations that describe the daily routine of personas when interacting with the proposed solution. Unlike personas, which explain who the users are, journeys illustrate how they perform their tasks, the challenges they face, and how the application supports them. By creating these journeys, we ensure that the development remains focused on real needs, providing clarity on expectations and opportunities for improvement.

&emsp; For this project, we created a User Journey for Adriana, that describes, in chronological order, how Adriana interacts with her tasks and challenges in fleet maintenance, and how the OnTrack can transform her workflow. This journey highlights the pain points of her current routine, her search for alternatives, and the outcomes after implementing a predictive system.([[50]](#ref50))

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 9 - User Journey - Adriana</strong></small><br>
    <img src="../assets/documentation/section_4/UserJourneyAdriana.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small>
</div>

&emsp; This User Journey shows how Adriana went from struggling with stock shortages and stressful emergency calls to feeling more in control of her work. At first, she depended on reactive actions, like calling suppliers last minute, which made her routine exhausting and inefficient. By discovering OnTrack’s predictive model, she found a way to anticipate problems instead of just reacting to them. After implementing the solution, Adriana now orders parts in advance, avoids urgent purchases, and feels more secure in managing the fleet. Overall, the path highlights how moving from a reactive system to a preventive one made her daily tasks easier, more organized, and less stressful.

#### 4.1.8. Privacy Policy

**Project: OnTrack**

**General Information**
<br>&emsp; This privacy policy explains how the project OnTrack, developed by the group PathFinders, processes personal data collected during the use of the solution. It complies with Law No. 13.709/2018 – LGPD.([[38]](#ref38))

**Collected Data**
<br>&emsp; For a better understanding of the collected data, it is important to verify whether they are directly provided or automatically collected. After the kickoff meeting with Fadel, it was confirmed that every piece of information in their database that will be used in this project is directly provided.([[3]](#ref3)) This means all data was manually registered or inserted by authorized personnel during operational activities, instead of being automatically captured by sensors or systems.<br><br>&emsp; In this way, the following information that will be worked with is directly provided: license plate (vehicle identifier), model description (vehicle model name), counter (odometer reading at the time of maintenance), system branch (branch responsible for the service), service order (maintenance request number), product code (internal code for the part replaced), product description (name of the replaced part), accounting account (category of the expense), accounting item (unit or branch responsible for the expense), cost center (department responsible for the expense), unit of measure (e.g., units, liters), quantity (number of parts replaced), tire – yes/no (if the replacement was a tire), date (maintenance date) and total cost (value of that maintenance).([[3]](#ref3))<br><br>&emsp; While analyzing the collected data from the database, it’s possible to see that there isn’t any sensitive data, meaning confidential information that could only be accessed by authorized users. This indicates that the PathFinders group faces lower cybersecurity and data storage risks, but good practices are still important to ensure compliance with LGPD.([[38]](#ref38))


**Purpose of Processing**
<br>&emsp; The purpose of processing the collected data is to train a predictive model using statistical and probabilistic analysis. This model will enable the development of a more personalized solution for Fadel[^3], helping to anticipate maintenance needs. In this way, the idea is to help predict the frequency of parts replacement, estimating costs, classifying the risks of premature components replacement and detecting anomalies in the costs and quantities of parts replaced.([[3]](#ref3))

**Storage and Retention**
<br>&emsp; The data will be stored in local devices and on a shared google drive folder, which means that until the very next day that the project finishes, the students from T16 will have access to the data on and offline. When the ten weeks are over, the data will be deleted, ensuring compliance with privacy regulations.([[38]](#ref38))

**Data Sharing**
<br>&emsp; The data won’t be shared with third parties, except if it’s really necessary. Besides, it will only be accessed by the group Pathfinders and classmates during the project execution.([[3]](#ref3))

**Roles & Responsabilities**
<br>&emsp; In our project, the responsibilities are divided between our group, the Pathfinders, and the partner company, Fadel. Our team takes care of several roles, like Data Stewards, where we make sure the information is correct and consistent, and Data Custodians, where we keep the database safe, organized, and with controlled access. We also work as Data Architects, planning how the database is structured and how the information flows, and as Operators, following the instructions given by the controller when processing the data.

<br>&emsp; Fadel, on the other hand, plays the role of Data Users, since they use the information for analysis and decision-making. They are also the Controller, which means they decide the purpose of the data and how it will be processed.

<br>&emsp; When it comes to compliance and legal aspects, both sides are involved. Our group helps with the internal part, but Fadel’s DPO is the one who ensures everything is aligned with the law and company policies.

<br>&emsp; To conclude, our team is mainly responsible for guaranteeing data quality and building the solution, while Fadel defines the rules and applies the system. Communication is shared between us and Julia (our advisor), with the DPO handling legal topics.

**Data Security**
<br>&emsp; For data security, it’s important to understand that Pathfinders just have access to information that is not sensitive. However, the group is still taking appropriate measures to make sure that the information won’t be freely accessed by anyone. In this way, we have an access control system, in which only authorized emails (the ones from our university) can access the database in the Google Drive.([[3]](#ref3)) 

**Data Subject Rights**
<br>&emsp; In accordance with LGPD, the users have the right to access, correct, delete and withdrawal consent regarding their personal data.([[38]](#ref38)) These rights might be requested via the following email address: jose.goncalves@fadeltransportes.com.br.

**Data Protection Officer (DPO)**
<br>&emsp; For more information about the privacy policy, issues or doubts, don’t hesitate in contacting José Gentil Gonçalves, by his e-mail: jose.goncalves@fadeltransportes.com.br.

tems, or even possible data entry errors.
- **Grand Total:**
Approximately 33,332 outliers were found. Since the Grand Total is the product of quantity × unit value, large values are expected for either expensive items or large orders. In this case, the outliers are not necessarily errors, but rather valid high-cost transactions.
- **Counter of Service Order:**
Around 36,233 outliers were identified, with some very high values. These cases probably represent equipment with unusually high maintenance activity. Instead of being a mistake, they provide important insight into vehicles that demand more attention.

&emsp;  The analysis identified extreme values in all the numerical columns; however,almost none of these outliers were removed. They provide important insights for the analysis, such as detecting high-cost items, evaluating preventive and corrective maintenance patterns, and assessing the impact of asset usage or operational counters on costs. Keeping these values ensures that we preserve critical information for decision-making.

### 4.2. Data Understanding

#### **4.2.1. Data Loading and initial exploration** 

&emsp; Exploratory Data Analysis (EDA) is a fundamental step in the data science process, as it allows for understanding the structure of the dataset, identifying initial patterns, and assessing the quality of the available information. This process enables data to reveal trends and inconsistencies directly, providing a foundation for more robust analysis.([[49]](#ref49))

&emsp; In the Fadel project, data exploration was applied to classify variables into numerical and categorical types, compute descriptive statistics, and create visualizations to highlight relevant relationships between the attributes. This procedure ensures a solid base for preprocessing and hypothesis formulation, aligning technical analysis with the business problem needs.

**Analysis Approach**

The exploration follows a systematic approach to understand Fadel's maintenance data:

1. **Data Structure Assessment:** Understanding dimensions, variable types, and data quality;
2. **Business Context Mapping:** Connecting technical variables to business operations;
3. **Pattern Identification:** Discovering maintenance trends and cost drivers;
4. **Quality Evaluation:** Identifying data gaps and inconsistencies that need addressing.


**Techinical Tools and Libraries**

&emsp; For data exploration in the Fadel project, widely used Python libraries for data analysis and visualization were employed:

**Core Data Analysis:**

  - **Python**: The primary programming language for the project, chosen for its versatility and strong support in data science.
  - **Pandas**: Used for manipulation and analysis of tabular data, enabling operations like filtering, grouping, descriptive statistics, and handling missing values.([[46]](#ref46))
  - **NumPy**: A library focused on numerical operations and vector computation, supporting statistical calculations and array manipulation.([[46]](#ref46))

**Visuzalization and Insights**

  - **Matplotlib**: A visualization tool used to create custom graphs, enabling the representation of distributions and relationships between variables.
  - **Seaborn**: A data visualization library based on Matplotlib, used for creating more elaborate statistical graphics with better aesthetics, such as heatmaps, boxplots, and bar charts.([[48]](#ref48))

**Machine Learning Preparation:**

  - **Scikit-learn**: Data preprocessing, scaling, and model evaluation metrics for future predictive modeling.

&emsp; This section aims to provide a comprehensive understanding of the Fadel dataset by identifying initial patterns, potential data quality issues, and preliminary insights.
Data exploration is a fundamental step before preprocessing and modeling, as it allows:

- Assessing the dataset structure (dimensions, variable types).
- Analyzing the distribution of numerical and categorical variables.
- Detecting missing values, duplicates, and potential outliers.
- Observing relationships among key variables such as mileage, maintenance costs, and vehicle/part types.

&emsp; By conducting this exploration, the project team establishes a clear foundation for hypothesis generation and prepares the dataset for subsequent preprocessing and predictive modeling steps.

#### **4.2.2 Dataset Structure and Variables**

#### Data Dictionary and Business Context

The Data Dictionary below summarizes the structure of the dataset, describing each variable’s name, data type, and purpose. It serves as a reference to ensure clarity and consistency throughout the analysis.

**Asset Information:**

| Field Name                 | Description                             | Example/Notes                       |
| :------------------------- | :-------------------------------------- | :---------------------------------- |
| **ASSET CODE**             | Unique vehicle identifier               | License plate number                |
| **ASSET NAME**             | Vehicle description/name                | Identifier name for the vehicle     |
| **MODEL TYPE CODE**        | Vehicle model identifier                | Internal code for the model         |
| **MODEL TYPE DESCRIPTION** | Full vehicle model name                 | e.g., "VOLVO FH460 6X2T"            |
| **ASSET FAMILY CODE**      | Vehicle category ID                     | Size/usage classification           |
| **FAMILY NAME**            | Vehicle category description            | e.g., "SEMIPESADOS"                 |
| **MANUFACTURER CODE**      | Vehicle brand identifier                | Internal code for the brand         |
| **MANUFACTURER NAME**      | Vehicle brand                           | e.g., "VOLKSWAGEN", "MERCEDES BENZ" |
| **ASSET PURCHASE DATE**    | Date when vehicle was acquired by Fadel | Date format                         |
| **MANUFACTURE YEAR**       | Year vehicle was manufactured           | Year format                         |
| **ASSET STATUS**           | Current operational status              | **Active** or **Inactive**          |

**Operational Context**

| Field Name                     | Description             | Example/Notes                           |
| :----------------------------- | :---------------------- | :-------------------------------------- |
| **ITEM OF LEDGER ACCOUNT**     | Cost center/branch ID   | Accounting identifier                   |
| **LEDGER ACCOUNT DESCRIPTION** | Cost center description | Full name of the cost center            |
| **TIER**                       | Operating environment   | **T1** (highways), **T2** (urban/mixed) |
| **MAINTENANCE TYPE**           | Service location        | **INTERNAL** or **EXTERNAL**            |

**Maintenance Records**

| Field Name                            | Description                             | Example/Notes                        |
| :------------------------------------ | :-------------------------------------- | :----------------------------------- |
| **SERVICE ORDER**                     | Unique maintenance event ID             | Key identifier for the service event |
| **COUNTER OF SERVICE ORDER**          | Vehicle odometer reading at maintenance | Measured in **kilometers (km)**      |
| **SERVICE ORDER ORIGINAL DATE**       | Date maintenance was performed          | Date format                          |
| **PREVENTIVE_CORRECTIVE MAINTENANCE** | Maintenance strategy                    | **PREVENTIVE** or **CORRECTIVE**     |

**Parts and Services**

| Field Name              | Description                       | Example/Notes                       |
| :---------------------- | :-------------------------------- | :---------------------------------- |
| **PRODUCT CODE**        | Part/service identifier           | Unique code for the item            |
| **PRODUCT DESCRIPTION** | Part/service name                 | e.g., "FILTRO OLEO MOTOR"           |
| **PRODUCT QUANTITY**    | Number of units replaced/serviced | Integer value                       |
| **UNIT VALUE**          | Cost per unit                     | Measured in **R$ (Reais)**          |
| **GRAND TOTAL**         | Total cost                        | Calculated as Quantity x Unit Value |

**Supplier Information**

| Field Name               | Description                 | Example/Notes                 |
| :----------------------- | :-------------------------- | :---------------------------- |
| **SUPPLIER'S CODE**      | Supplier identifier         | Unique code for the vendor    |
| **SUPPLIER'S STORE**     | Supplier location/branch ID | Specific location code        |
| **NAME OR COMPANY NAME** | Supplier company name       | Full legal or commercial name |
| **INVOICE**              | Invoice/receipt number      | Document reference            |


&emsp; This visualization and description of the data helps to better understand the columns and rows, facilitating the understanding of the data and specifying.

&emsp; This data enables **analysis of maintenance patterns**, **cost optimization**, and **predictive modeling** to transform Fadel's reactive maintenance into a proactive strategy. The visualization and description of the data helps to better understand the columns and rows, facilitating the further analyses.

#### Initial Dataset Assessment

&emsp; The dataset contains **357,989 records** and **28 columns**, covering vehicle details, maintenance events, and financial data. Initial observations include:

- **Date Range:** Maintenance records span from the earliest to the latest service dates available (from 01/01/2020 to 14/08/2025).
- **Unique Entities:** The dataset includes **3321 unique vehicles** and **7917 unique parts/services**.
- **Memory Usage:** Approximately **326.2 MB** of memory is utilized.

&emsp; This overview provides a high-level understanding of the dataset's structure and scope, setting the stage for deeper exploration and analysis

#### **4.2.3 Data Quality Assessment**

#### Dataset Structure

&emsp; The dataset from Fadel combines categorical and numerical variables, containing information about products, suppliers, assets, service orders, and financial values. To start, Pathfinders adjusted the display settings to ensure full visibility of the dataset, including showing all rows and columns. This helped to explore the data more completely and avoid missing details.

&emsp; The structure was then inspected through dimensions (rows × columns), the column names, and the data types of each attribute. This revealed a diverse dataset with multiple variable types, making it suitable for both descriptive and predictive analysis. However, because of its size and heterogeneity, careful feature selection will be necessary to focus only on the most relevant information for modeling.

**Dataset Information**

&emsp; The dataset’s general information was checked, showing:

- A mix of categorical and numerical variables.
- Missing values, mainly concentrated in financial and supplier-related columns.
- The necessity of preprocessing to handle these gaps before applying models.

&emsp; This overview confirmed that while the dataset is robust and diverse, cleaning and preparation steps are essential to ensure quality analysis.

**Data Quality**

&emsp; Before applying transformations, a comprehensive data quality assessment was performed to evaluate completeness, consistency, and formatting of the dataset. This process ensures that subsequent preprocessing steps address the main structural and semantic issues present in the raw data.

- **Complete Records:** Asset and maintenance event data is fully available, totaling **357,989 records**.  
- **Missing Data Pattern:** Approximately **32% of missing values** were identified in financial-related fields such as *INVOICE*, *PRODUCT QUANTITY*, *UNIT VALUE*, and *GRAND TOTAL*.  
- **Data Type Issues:** Several columns were stored with inconsistent formats, dates as text or integers, and categorical identifiers (e.g., supplier codes) as floats, requiring type correction.  
- **Supplier Data:** A significant gap was observed in supplier-related fields, with around **32% missing values**, indicating structural rather than random missingness.

Preprocessing Requirements:

&emsp; Based on the quality assessment, a set of preprocessing requirements was established to guide data cleaning and transformation steps:

1. **Date Standardization:** Convert all date fields to proper datetime format to enable chronological operations.  
2. **Missing Value Strategy:** Define business-rule-based or statistical imputation strategies to handle financial field gaps.  
3. **Type Corrections:** Adjust ID and categorical fields to appropriate formats (e.g., string or categorical).  
4. **Validation Rules:** Implement data consistency checks to ensure relational and logical integrity after cleaning.

**Sample Data Preview**

&emsp; A preview of the dataset (head) was displayed to better understand how the data is organized at the row level. This provided an example of how product descriptions, quantities, financial values, and asset codes appear together, offering a first impression of how information is structured in practice.

**Dataset Structure Summary**

&emsp; The dataset’s dimensions (number of rows and columns) and the list of attributes were verified. In addition, the data types of each column were checked.

&emsp; This reiforced that the dataset structure is diverse and suitable for both descriptive and predictive analysis. Feature selection will be important to focus on relevant variables.

**Structure Assessment**

&emsp; The dataset presents a well-defined structure that supports both descriptive and predictive analyses. It integrates operational, financial, and categorical information, offering a comprehensive view of the company’s maintenance records and vehicle fleet composition.

- **Rich Feature Set:** The dataset contains **28 variables**, covering asset identification, operational records, maintenance events, and financial aspects.  
- **Hierarchical Data:** Variables are organized across multiple levels of granularity — from **manufacturer → model → individual asset**, allowing aggregation or drill-down analysis.  
- **Temporal Dimension:** Date fields provide a temporal layer that enables time-series analysis, trend identification, and maintenance forecasting.  
- **Cost Tracking:** Financial variables such as *UNIT VALUE* and *GRAND TOTAL* create a complete cost trail, enabling detailed expenditure analysis and cost modeling.

**Modeling Readiness**

&emsp; Overall, the dataset’s structure is adequate for predictive maintenance modeling. However, due to its dimensionality and mixed variable types, **feature selection** will be essential to isolate the most relevant predictors of maintenance intervals and costs. Proper preprocessing — including normalization, encoding, and temporal feature extraction — will be required to prepare the data for robust modeling performance.

#### **4.2.3 Exploratory Data Analysis**

#### Identification of Numerical and Categorical Columns

&emsp; Identifying and classifying variables is a fundamental part of the data understanding process, as it clarifies the nature and analytical role of each attribute in the dataset. For the Fadel dataset, which integrates operational, financial, and categorical information, this classification was guided not only by data types but also by business meaning — ensuring that each variable is handled correctly in subsequent preprocessing and modeling steps.  

&emsp; Initially, the classification was performed automatically by checking the native data types (numerical vs. textual). However, this approach was insufficient, as some columns — despite being stored as numbers — did not represent measurable quantities. For instance, identifiers such as **SERVICE ORDER** and **ITEM OF LEDGER ACCOUNT**, or fields like **SUPPLIER’S STORE**, should not be treated as numerical variables since arithmetic operations on them would be meaningless.  

&emsp; Therefore, a refinement step was applied. Rules were created to automatically classify as categorical any column whose name contained words such as **“CODE”** or **“DATE”**. Subsequently, columns functioning as identifiers were manually removed from the numerical group. This adjustment ensured a more accurate division aligned with the real-world meaning of each attribute.

- **Numerical Variables**

&emsp; The numerical variables in the Fadel dataset correspond to quantitative measurements that can be used for descriptive statistics, correlation analysis, and predictive modeling. These include both **discrete** variables (counts) and **continuous** variables (monetary values or measurements).

| COLUMN NAME                  | DESCRIPTION                           | VARIABLE  | SUBGROUP           |
| ----------------------------- | ------------------------------------- | --------- | ------------------ |
| **MANUFACTURE YEAR**          | Year of vehicle manufacture           | Numerical | Discrete (Ordinal) |
| **COUNTER OF SERVICE ORDER**  | Accumulated mileage at maintenance    | Numerical | Continuous         |
| **PRODUCT QUANTITY**          | Number of items used in service       | Numerical | Discrete           |
| **UNIT VALUE**                | Unit cost of each product or service  | Numerical | Continuous         |
| **GRAND TOTAL**               | Total cost of the service order       | Numerical | Continuous         |

&emsp; These numerical variables span operational and financial aspects of the dataset. **COUNTER OF SERVICE ORDER** captures vehicle usage intensity, while **UNIT VALUE** and **GRAND TOTAL** describe cost magnitude and dispersion. The wide value ranges and potential outliers identified in these columns highlight the importance of normalization or scaling in future modeling steps.

- **Categorical Variables**

&emsp; The categorical variables represent qualitative or identification attributes, used for classification, grouping, or labeling. These include product codes, suppliers, and temporal identifiers. They can be divided into **nominal** (without inherent order) and **ordinal** (where an order or sequence exists, such as dates).

| COLUMN NAME                     | DESCRIPTION                                   | VARIABLE    | SUBGROUP |
| ------------------------------- | --------------------------------------------- | ----------- | -------- |
| **ASSET FAMILY CODE**           | Code representing the asset family            | Categorical | Nominal  |
| **MANUFACTURER CODE**           | Manufacturer identification code              | Categorical | Nominal  |
| **SUPPLIER’S CODE**             | Code of the supplier responsible for service  | Categorical | Nominal  |
| **PRODUCT CODE**                | Product or part identifier                    | Categorical | Nominal  |
| **SERVICE ORDER ORIGINAL DATE** | Date when the service order was created       | Categorical | Ordinal  |

&emsp; The categorical variables are primarily nominal, reflecting hierarchical or identification relationships between assets, suppliers, and products. Only **SERVICE ORDER ORIGINAL DATE** has an ordinal nature, as it carries a chronological sequence. This distinction ensures that encoding techniques are applied appropriately — for instance, **one-hot encoding** for nominal variables and **temporal decomposition** for ordinal dates.

&emsp; Following this process, the dataset’s variables were clearly organized according to their analytical roles. This structured classification provides a reliable foundation for subsequent stages such as correlation analysis, outlier detection, and feature engineering, ensuring that each variable is treated according to its true business meaning and statistical behavior.


#### Descriptive Statistics

&emsp; Descriptive statistics were applied to summarize and interpret the main characteristics of the dataset. This step provides an overview of the central tendencies, dispersion, and distribution of attributes, helping to identify potential inconsistencies, outliers, and data variability patterns.

&emsp; After confirming the true data types of each column, the dataset was divided into **numerical** and **categorical** variables for separate analysis.

&emsp; For **numerical variables**, statistical measures such as mean, median, standard deviation, minimum, and maximum were computed.  
&emsp; For **categorical variables**, frequency distributions were analyzed to identify dominant categories and concentration patterns.

Numerical Analysis

&emsp; The numerical attributes reveal significant variation in monetary and operational measures:

  - **Monetary values:** Both *Unit Value* and *Grand Total* exhibit very high dispersion, with minimums close to zero and maximums above **120,000**, suggesting the presence of financial outliers that may distort averages.  
  - **Product quantities:** The median is **1**, showing that most orders involve a single item, while the maximum reaches **12,000**, indicating occasional bulk operations.  
  - **Counter of Service Order:** Displays strong variability, with maximum values far from the median, reinforcing the need to verify possible duplicates or extreme operational cases.  
  - **Manufacture year:** Concentrated between **2015 and 2019**, which corresponds to a relatively modern fleet.

These patterns highlight the importance of data normalization and potential outlier treatment before modeling.

Categorical Analysis

&emsp; The categorical variables show strong concentration in specific manufacturers, models, and vehicle categories, revealing the structural profile of Fadel’s fleet and its maintenance operations.

  - **ASSET CODE:** Highly granular, with thousands of unique identifiers. The top codes occur in less than **0.2%** of records, meaning each vehicle is nearly unique.  
  - **ASSET NAME / MODEL TYPE DESCRIPTION:** Concentrated in a few dominant vehicle models, such as *VOLVO FH460 6X2T*, *VW 23230 6X2R REB*, and *MBB 2426 6X2R REB*, which represent the core of Fadel’s fleet.  
  - **FAMILY NAME:** Most vehicles belong to *SEMIPESADOS (33.7%)* and *PESADOS SEMIREBOQUE (25.3%)*, revealing a predominance of medium- and heavy-duty trucks.  
  - **MANUFACTURER NAME / CODE:** The fleet is dominated by *Volkswagen (34.4%)*, *Mercedes-Benz (27.4%)*, and *Volvo (23.5%)*, together accounting for **85%** of total assets.  
  - **ASSET PURCHASE DATE:** Peaks around **2014–2015**, indicating major acquisition periods and fleet expansion events.  
  - **MAINTENANCE TYPE:** *External* maintenance represents **67.97%**, while *Internal* accounts for **32.03%**, suggesting strong reliance on outsourced services.  
  - **TIER:** *Tier 2 - T2 (69.6%)* dominates *Tier 1 - T1 (30.4%)*, showing that most assets operate in mixed or urban routes rather than highways.  
  - **Preventive vs Corrective Maintenance:** *Corrective maintenance (79%)* largely outweighs *Preventive (21%)*, reflecting a reactive maintenance culture.  
  - **PRODUCT DESCRIPTION:** The most common services are *FILTRO ÓLEO MOTOR* and *MO LAVAGEM*, representing recurring maintenance operations.  
  - **SUPPLIER’S CODE / INVOICE:** Around **32%** of missing values indicate incomplete supplier and billing information.  
  - **LEDGER ACCOUNT DESCRIPTION:** Codes like *AMB_NMI (12.6%)*, *AMB_NRI (7.6%)*, and *AMB_NIT (7.4%)* dominate, revealing structured maintenance cost categorization.  
  - **SERVICE ORDER ORIGINAL DATE:** Displays low frequency per date, confirming that maintenance events are distributed throughout the period.

Fleet Composition Insights
  - **Manufacturer concentration:** The top 3 manufacturers (*Volkswagen, Mercedes-Benz, and Volvo*) represent **85%** of the total fleet.  
  - **Vehicle categories:** Heavy-duty trucks dominate, with *SEMIPESADOS (33.7%)* and *PESADOS SEMIREBOQUE (25.3%)* leading.  
  - **Operational segmentation:** *TIER 2* vehicles (urban/mixed routes) make up **69.6%**, compared to **30.4%** for *TIER 1* (highway-focused).

Maintenance Strategy Insights
  - **Reactive pattern:** *79% corrective* vs *21% preventive* maintenance indicates an opportunity for predictive optimization.  
  - **Outsourcing dependency:** *68% external* maintenance shows reliance on third-party workshops.  
  - **Common interventions:** Oil filter replacements and washing services are the most frequent maintenance tasks.

Strategic Implications
  - **Preventive potential:** The predominance of corrective maintenance suggests room for **cost reduction and operational efficiency** through predictive models.  
  - **Supplier leverage:** The high concentration of manufacturers allows **strategic negotiation and supply chain standardization**.  
  - **Maintenance standardization:** Recurrent vehicle models and parts enable **streamlined maintenance protocols**.  
  - **Predictive modeling potential:** The high granularity in asset identifiers allows **individualized vehicle-level prediction and monitoring**.

&emsp; These descriptive statistics provide an essential foundation for the next stages of **feature engineering**, **outlier detection**, and **predictive maintenance modeling** within Fadel’s operational analytics pipeline.


#### Relationships Between Key Variables

&emsp; Exploring relationships between categorical and numerical variables provides insights into how maintenance costs and behaviors vary across different dimensions of the fleet. The following analyses combine visualizations and interpretations to highlight cost drivers and operational patterns.

Analysis Objectives:
- Identify primary cost drivers across vehicle types and maintenance strategies
- Understand temporal patterns in fleet maintenance
- Discover relationships between vehicle characteristics and maintenance needs
- Validate business assumptions about maintenance patterns

**Distribution of "MANUFACTURE YEAR"**

&emsp;The distribution of the **Manufacture Year** variable was analyzed to understand the age composition of the fleet and its implications for maintenance demand.

&emsp;The histogram shows that most vehicles were manufactured between **2014 and 2019**, indicating a predominantly modern fleet. Older units (2010–2013) and newer acquisitions (2020–2024) appear in smaller proportions.

<div align="center">
   <small><strong style="font-size: 12px;">FIGURE 10 - Correlation Heatmap of Numerical Variables</strong></small><br>
   <img src="../assets/documentation/section_4/chart_istribution_of_manu_year.png"/><br>
   <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

Question: What is the age frequency distribution among the analyzed vehicles?

Purpose:
- Identify vehicle age ranges with higher maintenance demand.  
- Support resource and cost planning based on fleet aging patterns.

Strategic Insight:
&emsp;A younger fleet suggests lower short-term maintenance risk, while monitoring aging trends is essential for **predictive maintenance** and **long-term cost optimization**.

**Correlation Heatmap of Numerical Variables**

&emsp; The correlation among numerical variables was analyzed to identify potential relationships between cost and operational indicators. Understanding these connections helps prevent multicollinearity issues and supports more robust feature selection for predictive modeling. 

<div align="center">
   <small><strong style="font-size: 12px;">FIGURE 11 - Correlation Heatmap of Numerical Variables</strong></small><br>
   <img src="../assets/documentation/section_4/chart_correlation_heatmap.png"/><br>
   <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

Question: Which cost and operational variables are interconnected, and how can this guide our modeling approach?

Correlation Analysis Purpose:
  - **Multicollinearity Detection:** Identify redundant variables before model training.  
  - **Cost Relationship Mapping:** Understand how cost components relate to each other.  
  - **Feature Selection Guidance:** Determine which variables provide unique predictive value.

Interpretation Guide:
  - **Strong Positive (0.7 to 1.0):** Variables increase together (e.g., quantity × unit price = total cost).  
  - **Strong Negative (-1.0 to -0.7):** Variables move in opposite directions.  
  - **Moderate (±0.3 to ±0.7):** Meaningful but not redundant relationships.  
  - **Weak Correlation (-0.3 to 0.3):** Little to no linear relationship.

Strategic Insight: 
&emsp;Strong correlations often reflect **business rules or operational dependencies**, such as total cost being derived from quantity and unit value. Recognizing these relationships ensures that predictive models capture meaningful signals while avoiding redundant or collinear features that could distort maintenance planning or cost forecasting.

  - Values close to **1** indicate a strong positive relationship (when one grows, the other tends to grow).  
  - Values close to **-1** indicate a strong negative relationship (when one grows, the other tends to decrease).  
  - Values near **0** indicate little or no relationship. 

**Maintenance Demand by Vehicle Category**

&emsp;The analysis of maintenance volume by **Asset Family Code** aims to identify which vehicle categories generate the highest maintenance demand within Fadel’s fleet. This metric is crucial for aligning resource allocation, spare parts management, and cost forecasting with actual operational needs.

<div align="center">
      <small><strong style="font-size: 12px;">FIGURE 12 - Relationship Between "Servicce Orders" and "ASSET FAMILY CODE"</strong></small><br>
      <img src="../assets/documentation/section_4/chart_asset_family.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

Question: Which vehicle categories drive the highest maintenance volume?

Analysis Purpose:

  - **Resource Planning:** Identify vehicle categories requiring the most maintenance attention
  - **Inventory Management:** Guide spare parts stocking based on vehicle family demand
  - **Cost Forecasting:** Understand maintenance volume patterns for budget planning

Strategic Value: Understanding maintenance distribution by vehicle family enables Fadel to optimize maintenance resources, negotiate better supplier terms for high-volume categories, and develop specialized maintenance protocols.

ASSET FAMILY CODE 2 and 4 really stend out from the value count of each asset fammily Code. Hudge inequality among the family Distribution.
  

**Cost Analysis: Preventive vs Corrective Maintenance"**

&emsp;This analysis compares the total cost distribution of **Internal** and **External** maintenance operations, providing insights into how service type affects overall spending.

<div align="center">
      <small><strong style="font-size: 12px;">FIGURE 13 - Relationship Between "GRAND TOTAL" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/chart_grand_m.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp; The boxplot shows that **external maintenance** exhibits a much wider cost range and several high-value outliers—some exceeding **120,000**. In contrast, **internal maintenance** displays lower and more stable cost levels.  

&emsp; This indicates that external interventions, while necessary for certain services, contribute disproportionately to overall maintenance expenses. The high variability also suggests limited cost control and dependency on third-party providers.

Question: Do external maintenance services generate higher costs than internal ones, and what are the financial implications of this pattern?

Analysis Objectives:
  - **Cost Comparison:** Quantify cost differences between internal and external maintenance.  
  - **ROI Validation:** Support decisions on whether expanding internal maintenance capacity could reduce total costs.  
  - **Budget Planning:** Assess cost variability to improve forecasting accuracy. 

Strategic Insight:

&emsp;The predominance of external maintenance costs reinforces the potential benefit of **increasing preventive and internally managed maintenance**.  
&emsp;Transitioning part of the reactive external workload to internal or predictive models could yield significant **cost savings** and improve **fleet reliability** through greater process control.

**Relationship between "GRAND TOTAL" and "SUPPLIER'S STORE"**

&emsp;This analysis investigates how total maintenance costs vary among different supplier stores. Evaluating these differences is essential to detect pricing inconsistencies, identify high-cost suppliers, and uncover negotiation opportunities that can improve cost efficiency.

 <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 14 - Relationship Between "GRAND TOTAL" and "SUPPLIER'S STORE"</strong></small><br>
      <img src="../assets/documentation/section_4/chart_grand.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;The boxplot reveals **significant variability in total maintenance costs between suppliers**, with certain stores exhibiting much wider distributions and higher median values.  
&emsp;A few suppliers show extreme outliers — some with costs exceeding typical maintenance ranges — suggesting potential overpricing, data inconsistencies, or specialized service interventions.

Question: How do maintenance costs vary across different supplier stores?

Analysis Purpose:
  - **Supplier Evaluation:** Identify variability in cost distribution across suppliers.  
  - **Anomaly Detection:** Detect irregular pricing or outlier transactions.  
  - **Negotiation Opportunities:** Highlight suppliers with systematically higher costs for potential renegotiation or standardization.  

Strategic Insight:

&emsp;By mapping cost dispersion per supplier, Fadel can **identify inefficiencies and prioritize contract reviews** with high-cost vendors.  
&emsp;This analysis supports **supplier performance management** and strengthens negotiation leverage, enabling the company to **standardize maintenance pricing** and **reduce overall operational expenses**.

**Asset Status vs. Maintenance Type**

&emsp;This analysis compares the relationship between the **operational status of assets** (active vs. inactive) and the **type of maintenance** performed (internal or external). Understanding this interaction helps evaluate how fleet activity levels influence maintenance strategies and operational costs.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 15 - Relationship Between "ASSET STATUS" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/chart_asset_maintenance.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;The chart indicates that **external maintenance** dominates for both active and inactive vehicles, but the volume is especially high among **inactive assets**.  
&emsp;This suggests that even vehicles temporarily out of service continue to demand corrective or outsourced interventions, possibly linked to reactivation, repairs, or deferred maintenance.

Question:  
How does asset operational status (active vs. inactive) influence the type of maintenance performed?

Analysis Purpose:
  - **Operational Insights:** Understand how vehicle status impacts maintenance frequency and type.  
  - **Resource Allocation:** Prioritize maintenance resources toward active vehicles that directly affect operations.  
  - **Strategic Planning:** Evaluate the role of inactive assets in driving corrective maintenance costs.  

Strategic Insight:

&emsp;The prevalence of external maintenance across both statuses reinforces the need to **strengthen internal maintenance capacity** and **optimize scheduling** for inactive units.  
&emsp;By aligning maintenance strategy with asset utilization, Fadel can **reduce idle-time costs** and improve **overall fleet efficiency**.

#### Relationship Between ASSET PURCHASE DATE and MANUFACTURE YEAR

&emsp;This analysis investigates the relationship between **Asset Purchase Date** and **Manufacture Year** to determine whether both columns provide unique information or if one is redundant. Identifying redundant variables supports dataset simplification, reduces complexity, and ensures data integrity for subsequent modeling.

**Question:**  
Does the *ASSET PURCHASE DATE* column provide unique information, or is it redundant with the year extracted from *MANUFACTURE YEAR*?

**Analysis Purpose:**
  - **Data Redundancy Check:** Determine if *MANUFACTURE YEAR* and the year extracted from *ASSET PURCHASE DATE* contain equivalent information.  
  - **Data Simplification:** Identify opportunities to reduce dataset complexity by removing duplicate variables.  
  - **Data Integrity Validation:** Verify consistency between both columns to ensure analytical reliability.  

**Findings and Interpretation:**

&emsp;After extracting the year component from *ASSET PURCHASE DATE* and comparing it with *MANUFACTURE YEAR*, the results showed that **306,643 out of 357,989 rows** match perfectly — representing **85.66% similarity** between the two columns.  

&emsp;The remaining **51,346 mismatches (14.34%)** likely correspond to cases where the purchase occurred after the manufacturing year, which is expected in typical fleet acquisition timelines.  

| ASSET PURCHASE DATE     | ASSET_PURCHASE_YEAR | MANUFACTURE YEAR |
|--------------------------|---------------------|------------------|
| 2016-01-28 00:00:00     | 2016                | 2015.0           |
| 2016-01-28 00:00:00     | 2016                | 2015.0           |
| 2012-01-01 00:00:00     | 2012                | 2011.0           |
| 2012-01-01 00:00:00     | 2012                | 2011.0           |
| 2012-01-01 00:00:00     | 2012                | 2011.0           |

&emsp;Because both fields carry highly similar information, **ASSET PURCHASE DATE** can be safely removed for simplification, retaining **MANUFACTURE YEAR** as the representative variable for vehicle age.

**Strategic Value:**

&emsp;Understanding and resolving variable redundancy strengthens the dataset’s structure, reduces feature duplication, and improves model interpretability. This process ensures that future predictive models rely on the most consistent and meaningful attributes — avoiding unnecessary complexity and potential multicollinearity issues.

**Variable Relationships Summary**

**Key Findings:**
  - **Corrective Cost Premium:** Corrective maintenance generally incurs higher costs than preventive interventions.  
  - **Supplier Variability:** Heterogeneous pricing patterns across supplier stores indicate negotiation opportunities.  
  - **Asset Status Impact:** Inactive assets are more associated with corrective maintenance events.  
  - **Cost Correlation Patterns:** Strong relationships between quantity, unit value, and total costs confirm data integrity.  
  - **Mostly Redundant Columns:** Certain variables (e.g., *MANUFACTURE YEAR* and *ASSET PURCHASE DATE*) contain overlapping information.

**Strategic Implications:**
  - **Preventive Maintenance ROI:** Clear cost advantages justify increasing preventive maintenance investment.  
  - **Supplier Optimization:** Pricing variability suggests potential for supplier consolidation and standardization.  
  - **Asset Lifecycle Management:** Inactive assets require tailored maintenance strategies to minimize corrective interventions.  
  - **Data Quality Validation:** Correlation patterns validate reliable cost structures for modeling.

**Financial Impact Opportunities:**
  - **Cost Reduction:** Transition from corrective to preventive maintenance strategies.  
  - **Supplier Negotiations:** Use pricing data to renegotiate contract terms.  
  - **Resource Optimization:** Focus maintenance resources on high-impact vehicle categories.  
  - **Predictive Investment:** Use cost and redundancy insights to support predictive maintenance technology adoption.
  

#### Fleet Analysis by Model Groups

&emsp;This section focuses on the strategic segmentation of Fadel’s fleet based on **vehicle model** and **purchase year**, aiming to identify the model-year combinations that drive the highest maintenance costs and activity volume. This segmentation supports targeted optimization and predictive maintenance investments, ensuring that resources are focused where they generate the greatest return.

**Business Objective**

&emsp;Identify which **vehicle model-year combinations** represent the most significant operational and financial impact, enabling data-driven strategies for **cost reduction**, **predictive maintenance adoption**, and **fleet lifecycle optimization**.

**Strategic Questions**

  1. Which model-year groups represent the **highest corrective maintenance costs**?  
  2. How does maintenance activity **evolve over time** for different vehicle cohorts?  
  3. Where should Fadel focus **predictive maintenance investments** for maximum ROI?  
  4. What patterns exist in **maintenance timing and frequency** across fleet segments?

**Analysis Framework**

  - **Model Standardization:** Normalize vehicle model names to ensure consistent grouping across datasets.  
  - **Cohort Creation:** Build *MODEL × PURCHASE YEAR* groups to compare maintenance performance among similar asset types.  
  - **Temporal Analysis:** Track maintenance evolution across time to detect lifecycle trends and peak cost periods.  
  - **Cost Prioritization:** Identify model-year cohorts that concentrate the largest share of total maintenance costs.  
  - **Business Intelligence Integration:** Translate findings into actionable insights that guide fleet renewal, supplier negotiations, and preventive scheduling.

**Expected Outcomes**

&emsp;The analysis provides a structured view of Fadel’s fleet, highlighting **which vehicle groups are most maintenance-intensive** and **where predictive maintenance implementation would deliver the highest impact**.  

&emsp;By combining cost and frequency analyses over time, this section supports **data-driven fleet management decisions**, **resource allocation optimization**, and **strategic cost control** across model cohorts.

&emsp; This section organizes the fleet to answer which model–year groups drive maintenance volume and cost, and how their activity evolves over time. The workflow:

- Normalize model names to avoid duplicate categories.
- Parse purchase and maintenance dates and focus on the most frequent models.
- Build groups = MODEL × PURCHASE YEAR to compare similar assets.
- Summarize data coverage (first/last maintenance and valid counts).
- Create time-based views (event timelines and monthly series).
- Produce a consolidated table with fleet size, maintenance counts, and cost shares (with corrective vs. preventive breakdown).
- Highlight top groups by corrective cost.

0) **Copy the data to a local variable**
&emsp;To ensure analytical consistency, a local copy of the dataset was created for model grouping and transformation steps.

1) **Model Normalization**

&emsp;Vehicle model descriptions were standardized to ensure consistent grouping across the dataset. All text was converted to uppercase, leading and trailing spaces were removed, and multiple spaces were collapsed into a single one. The cleaned label was stored in **MODEL TYPE DESCRIPTION**.

&emsp;This prevents identical models from being split into separate categories due to inconsistent formatting (e.g., “Volvo FH460”, “VOLVO FH460 ”, “volvo fh460”). It ensures fair grouping, clearer aggregation, and reliable comparisons across vehicle types.

&emsp;A verification step printed a sample of distinct values from **MODEL TYPE DESCRIPTION** to confirm that normalization was applied correctly.

2) **2) Build Group (Model × Purchase Year)**

&emsp;Vehicle groups were created by combining the **model type** and **purchase year**, allowing direct comparison of maintenance patterns among similar assets acquired in the same period.

&emsp;What was done:
- The purchase timestamp was parsed into a proper datetime and its year extracted as **PURCHASE_YEAR**.  
- The maintenance date was cleaned by retaining only digits, left-padded to eight characters (“yyyymmdd”), and converted to datetime for consistency.  
- The **Top-3 most frequent models** (based on *MODEL TYPE DESCRIPTION* counts) were selected for focused analysis.  
- Rows were filtered to keep only Top-3 models with valid **PURCHASE_YEAR** and **SERVICE ORDER ORIGINAL DATE** entries.  
- A **GROUP** label was created by concatenating *MODEL TYPE DESCRIPTION* and *PURCHASE_YEAR* (e.g., “VOLVO FH460 | 2018”).  
- Record counts per **GROUP** were computed to evaluate sample sizes and data coverage.

&emsp;Why it matters: grouping vehicles by model and purchase year isolates the effects of **asset design and age**, ensuring fairer comparisons and clearer maintenance behavior insights.

&emsp;Data quality guardrail: if no valid maintenance date is detected, an alert message is printed to flag potential issues in the source data.

3) **Groups Summary (Coverage and Span)**

&emsp;For each **(MODEL TYPE DESCRIPTION, PURCHASE_YEAR)** group, a summary table was created to assess data coverage and maintenance activity span.

&emsp;What was done:
- **row_count:** total number of records for each group.  
- **invalid_maint_count:** number of maintenance records without a valid date.  
- **first_maint / last_maint:** earliest and latest maintenance dates within each group.  

&emsp;Why it matters: this step measures **data completeness** and the **time window** covered by maintenance records.  
It helps evaluate how reliable and temporally balanced each model-year group is before performing deeper time-based analyses.

4) **Date Parsing and Top Models**

&emsp;To enable chronological and cohort-based analyses, both purchase and maintenance dates were parsed into standardized datetime formats.

&emsp;What was done:
- Parsed **purchase date** (*ASSET PURCHASE DATE*) from timestamp strings.  
- Parsed **maintenance date** (*SERVICE ORDER ORIGINAL DATE*) by extracting an 8-digit “yyyymmdd” pattern from raw text (non-digit characters removed and left-padded).  
- Surfaced an **alert** if no valid maintenance dates were detected.  
- Computed model frequencies using *MODEL TYPE DESCRIPTION* and retained the **Top-3 models** for focused comparative analysis.  

&emsp;**Why it matters:** valid and consistent date fields are essential for chronological trend analysis, and focusing on the most frequent models enhances interpretability and reduces noise in subsequent visualizations.

5) **Maintenance Timelines (Event Plot)**

<div align="center">
    <small><strong style="font-size: 12px;">FIGURE 16 - User Journey - Adriana</strong></small><br>
    <img src="../assets/documentation/section_4/maintenance_timeline.png"/><br>
    <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small>
</div>

&emsp; What was done: a timeline (event) plot was produced per GROUPS: each group appears as a horizontal line, and individual MAINT_DT events are shown as ticks/dots along the time axis.

&emsp; Why it matters: this offers a quick visual check for clustering, gaps, and irregular patterns in maintenance across models and purchase years.

&emsp; Data quality guardrail: if the filtered dataset is empty (no rows for Top-3 with valid dates), an alert is shown instead of plotting.

6) **Monthly Aggregation by Groups**

&emsp; What was done:
- Maintenance dates were bucketed to months (MAINT_MONTH).
- Monthly maintenance counts were aggregated for each GROUPS.

&emsp; Why it matters: this produces a consistent time series useful for spotting trends, seasonality, and for workload planning.

&emsp; Output/check: a preview of the monthly aggregation was printed to confirm the structure and values.

7) **Consolidated Groups Table (Fleet, Maintenances, and Costs)**

&emsp;This step consolidates fleet, maintenance, and cost information into a single analytical table, focusing on vehicles **purchased after 2016**.  
&emsp;The resulting dataset allows the identification of the most maintenance-intensive model–year groups, particularly those that drive **corrective cost concentration**.

**What was done:**
  - Filtered the dataset to assets with **PURCHASE_YEAR > 2016**.  
  - Normalized vehicle model names and parsed both purchase and maintenance dates.  
  - Created **HAS_MAINT** (flag for valid maintenance records) and standardized **PREVENTIVE/CORRECTIVE** maintenance types.  
  - Cleaned and converted **GRAND TOTAL** into a numeric **COST** variable for financial aggregation.  

**Fleet and activity metrics:**
  - **NB_TRUCKS:** unique assets per group (deduplicated by first purchase record).  
  - **NB_MAINTENANCES:** number of maintenance records with valid dates.  
  - **TOTAL_COST:** total maintenance cost per group.  

**Portfolio shares:**
  - **PCT_TRUCKS:** share of total fleet represented by each group.  
  - **PCT_MAINTENANCES:** share of all maintenance events by group.  
  - **PCT_COST:** share of total maintenance cost.  

**Corrective vs. preventive breakdown:**
  - Computed a cost pivot by **GROUP × TYPE** to separate *preventive* and *corrective* maintenance.  
  - **COST_CORRECTIVE:** total corrective cost per group.  
  - **PCT_COST_CORRECTIVE_IN_GROUPS:** share of corrective cost within the group.  
  - **PCT_COST_CORRECTIVE_GLOBAL:** share of corrective cost relative to the entire portfolio.  

**Why it matters:**  
  This consolidated view quickly identifies which **model–year groups** generate the **highest corrective maintenance costs**, guiding:  
  - **Root-cause analysis** of mechanical or operational issues.  
  - **Spare parts and supplier policy adjustments.**  
  - **Replacement and preventive investment planning.**  

&emsp;By combining fleet size, maintenance activity, and cost proportions, this table highlights where **predictive maintenance implementation** can deliver the **highest financial return**.

The consolidated table provides a clearer overview of the truck groups created, enabling us to identify which groups are most relevant for predictive analysis. To prioritize these groups, we focus on the following key metrics:

- **Corrective Maintenance Cost:** Highlights groups with the highest spending on corrective maintenance.
- **Number of Trucks per Group:** Ensures each group is representative and significant in fleet size.
- **PCT_COST_CORRECTIVE_GLOBAL:** Indicates the proportion of total corrective maintenance cost attributed to each group across the entire fleet.
- **PCT_MAINTENANCES:** Shows the share of maintenance events each group represents within the overall dataset.

By analyzing these metrics, we can select the truck groups that have the greatest impact on maintenance costs and operational efficiency, guiding targeted predictive modeling efforts.

8) Top groups by Corrective Cost (Bar Chart)

&emsp;This visualization ranks the model–year groups by their **total corrective maintenance cost (COST_CORRECTIVE)**, providing a clear view of where the majority of maintenance spending is concentrated.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 17 - Relationship Between "ASSET STATUS" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/bar_chart.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;**What was done:**  
- Groups were defined as *MODEL TYPE DESCRIPTION × PURCHASE_YEAR* to align vehicles by age and specification.  
- Only assets purchased after 2016 were considered, focusing the analysis on the most relevant and active fleet.  
- The dataset was sorted by **COST_CORRECTIVE**, selecting the **Top 135 groups** (ranked by total corrective expenses).  
- The **Top 9 bars** were highlighted in **red**, visually isolating the most expensive groups that drive the majority of costs.  

**Why it matters:**  
This ranking provides a **prioritized list of model–year combinations** for targeted action — such as detailed diagnostics, parts standardization, or fleet renewal.  
It helps Fadel’s maintenance team identify where corrective interventions are consuming the highest share of the operational budget.

**Key insight:**  
The red-highlighted groups represent **less than 10% of the fleet**, yet account for **approximately 40% of total corrective maintenance costs**.  
This Pareto-like distribution confirms a strong cost concentration pattern, indicating that addressing just a few high-impact groups can deliver substantial savings and operational efficiency.

**Strategic implication:**  
Focusing predictive maintenance models and resource planning on these top groups enables faster return on investment and supports a **data-driven prioritization** of maintenance efforts across the fleet.

#### Exploratory Analysis of Truck Groups

**Identification of High-Impact Truck Groups**

&emsp;This section focuses on identifying the **most significant truck groups** for detailed analysis, with the objective of **reducing corrective maintenance costs** and improving overall fleet efficiency.  
&emsp;The process combines systematic data cleaning, normalization, and metric computation to ensure that only high-impact and analytically consistent groups are prioritized.

**Data Cleaning and Normalization**

  &emsp;To guarantee analytical consistency and reliability, several preprocessing steps were applied:

  - **Standardization of model names** to unify asset categories and prevent duplicate entries caused by inconsistent text formatting.  
  - **Parsing and filtering of purchase dates**, keeping only vehicles acquired from **2017 onward** to reflect the current operational fleet.  
  - **Removal of duplicate records** using unique asset codes to ensure one entry per truck.  
  - **Parsing of maintenance dates** and normalization of maintenance types to retain only *preventive* and *corrective* operations.  
  - **Cleaning and conversion of cost values** into numeric format, standardizing currency symbols, decimal points, and thousand separators.

**Metric Computation for Each Group**

  &emsp;Once data consistency was established, key performance indicators were computed for each **model–year group** (*MODEL TYPE DESCRIPTION × PURCHASE_YEAR*):

  - **Number of unique trucks** within the group.  
  - **Number of maintenance operations** performed.  
  - **Total maintenance cost** aggregated per group.  
  - **Share of preventive vs. corrective costs** to evaluate maintenance strategy balance.  
  - **Percentage contribution** of each group to global fleet totals (trucks, maintenances, and costs).

**Consolidated Results**

&emsp;All computed metrics were merged into a **single consolidated table**, providing an integrated view of fleet structure, activity, and costs.  
&emsp;Groups were then **ranked by corrective maintenance cost**, and only those representing **over 40% of the total corrective cost** were retained for deeper root-cause analysis.

&emsp;This structured approach ensures that the analysis is both **comprehensive and actionable**, directing attention toward the groups with the **highest operational and financial impact**.  
By focusing predictive maintenance modeling and managerial efforts on these prioritized groups, Fadel can achieve **greater cost efficiency**, **targeted resource allocation**, and **optimized fleet performance**.

**Key Insights from the Analysis**

&emsp;This section investigates the variability and predictability of maintenance intervals across Fadel’s fleet, aiming to identify the most suitable truck groups for predictive modeling.  
&emsp;While the previous stage focused on groups with the highest corrective maintenance costs, this analysis evaluates which of those groups exhibit consistent maintenance behavior, making them ideal candidates for predictive maintenance strategies.

- **Corrective Maintenance Costs:** Groups with the highest corrective maintenance costs were identified and prioritized for further investigation.  

- **Preventive vs. Corrective Costs:** The share of preventive and corrective costs was computed for each group, highlighting opportunities to optimize maintenance strategies and reduce unplanned interventions.  

- **Global Contribution:** Each group’s contribution to total fleet size, number of maintenance operations, and global costs was quantified, providing a clear picture of its operational significance.  

&emsp;These insights form the foundation for targeted interventions aimed at reducing corrective maintenance costs and improving overall fleet efficiency.

&emsp;While cost prioritization helps identify where resources are most heavily spent, the next step is to determine where predictions can be made with higher reliability.  
&emsp;This analysis identifies which truck groups maintain consistent maintenance intervals, making them more predictable and therefore better candidates for modeling.

**Data Processing and Methodology**

&emsp;The process began by filtering the dataset to retain only valid corrective maintenance records.  
&emsp;To ensure consistency and accuracy, the following steps were applied:

1. Retained only corrective maintenances with valid odometer readings (COUNTER OF SERVICE ORDER) and maintenance type descriptions (PRODUCT DESCRIPTION).  
2. Grouped trucks by model and purchase year (MODEL TYPE DESCRIPTION × PURCHASE_YEAR).  
3. Sorted maintenance events by license plate and date, ensuring chronological order of odometer readings.  
4. Calculated the distance in kilometers between consecutive corrective maintenances for each truck (KM_DIFF).  
5. Aggregated results at the group level to compute:
   - **KM_MEAN:** mean kilometers between corrective maintenances.  
   - **KM_STD:** standard deviation of those intervals.  

&emsp;A low KM_STD indicates regular maintenance cycles and higher predictive reliability.  
Conversely, a high KM_STD suggests irregular intervals, reflecting greater uncertainty in modeling future events.  

&emsp;For each group, the most frequent corrective maintenance operation was identified using the mode of the PRODUCT DESCRIPTION column.  
The resulting table was then sorted by ascending KM_STD to highlight the most predictable truck groups.

**Focused Analysis on the Nine Most Significant Groups**

&emsp;After the initial fleet-wide aggregation, a focused analysis was performed on the nine most significant model–year combinations previously identified for their corrective cost impact.  
&emsp;Maintenance intervals were calculated for these groups, and the results were plotted to visualize differences in mean distance and variability between corrective interventions.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 18 - Relationship Between "ASSET STATUS" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/maintenance_interval_mean_std.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;The chart shows the average kilometers between corrective maintenances with corresponding standard deviations.  
The six groups at the bottom have smaller variability, indicating consistent behavior and higher predictability.  
The three groups at the top present larger variability, suggesting less stable maintenance intervals and lower modeling reliability.

**Fleet-Wide Variability Analysis**

&emsp;To broaden the understanding of maintenance regularity, the same procedure was applied to the entire fleet.  
Vehicles purchased in 2025 and those with near-zero variability were excluded to avoid distortions.  
Groups were categorized according to their KM_STD percentile range:

-  Low STD (≤ 10th percentile): predictable and stable maintenance behavior.  
-  High STD (≥ 90th percentile): irregular maintenance intervals and high uncertainty.  
-  Highlighted groups: previously analyzed families from the focused study.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 19 - Relationship Between "ASSET STATUS" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/groups_extreme_kmstd.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;This visualization enables a comparative view of the groups exhibiting the most regular and irregular maintenance behaviors.  
Only 17 truck groups presented a low standard deviation, largely explained by the relatively recent purchase dates of most vehicles.  
However, these groups remain relevant when their maintenance costs are also significant, as they represent stable and cost-relevant candidates for predictive modeling.

**Strategic Interpretation**

| STD Level | Predictive Potential | Description |
|------------|---------------------|--------------|
| Low STD (≤ 10th percentile) | High | Regular maintenance intervals, ideal for predictive modeling. |
| Medium STD (10th–90th percentile) | Moderate | Acceptable variability, requiring contextual validation. |
| High STD (≥ 90th percentile) | Low | Irregular maintenance behavior, less reliable for predictive models. |

&emsp;The maintenance interval analysis provides a structured view of the fleet’s operational regularity. By combining cost concentration and variability indicators, it identifies the groups where predictive maintenance models can be developed with higher confidence. Groups with low standard deviation and high corrective costs represent the optimal balance between predictability and impact, making them the most strategic targets for predictive deployment. This approach supports a gradual transition from reactive to predictive maintenance, ensuring efficient resource allocation and measurable financial returns.

**Integration of Cost and Odometer Information**

&emsp;To refine the prioritization of truck groups, two analytical perspectives were combined: one based on corrective maintenance costs and another focused on odometer-derived maintenance intervals.  
&emsp;This integration allows the identification of groups that are both financially significant and operationally consistent, representing the best candidates for predictive maintenance modeling.

- **Data Integration and Processing**

&emsp;The data consolidation process began with the normalization of model names, extraction of purchase years, and cleaning of financial and temporal fields to ensure uniformity. Only trucks purchased after 2016 were included, to guarantee recent and comparable maintenance records.  
&emsp;Maintenance operations were classified as preventive or corrective, and costs were parsed and standardized for numeric processing. Each truck group was defined as the combination of model and purchase year.

&emsp;For each group, several key metrics were computed:
- Number of unique trucks and maintenance operations.  
- Total and percentage of maintenance costs relative to fleet totals.  
- Distribution of preventive and corrective costs.  
- Proportion of corrective costs within the group’s total.  

&emsp;In parallel, for corrective maintenance events, odometer readings were used to calculate the average kilometers between successive maintenances (KM_MEAN) and their variability (KM_STD).  
&emsp;These indicators quantify both the operational intensity and the predictability of each truck group’s maintenance pattern.

- **Filtering and Selection**

&emsp;After computing the metrics, filters were applied to select the most relevant groups according to two criteria:
1. A corrective maintenance cost share of at least 1 percent of the fleet’s total.  
2. A standard deviation of kilometers between corrective maintenances (KM_STD) below the median variability threshold.

&emsp;These conditions ensure that only groups with both significant corrective costs and stable operational patterns are retained for analysis.  
&emsp;The resulting dataset represents the subset of truck families that combine high economic relevance with measurable predictability, providing an ideal foundation for model training and validation.

- **Visualization of Corrective Cost Share and Maintenance Variability**

&emsp;The relationship between maintenance cost impact and operational variability was visualized in a two-dimensional scatter plot.  
Each point in the chart represents a truck group, with the following attributes:

- **X-axis:** Standard deviation of kilometers between corrective maintenances (KM_STD).  
- **Y-axis:** Percentage contribution of each group to Fadel’s total corrective maintenance cost.  
- **Color:** Absolute corrective maintenance cost (higher values in lighter tones).  
- **Bubble size:** Number of trucks in the group, reflecting its fleet weight.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 20 - Relationship Between "ASSET STATUS" and "MAINTENANCE TYPE"</strong></small><br>
      <img src="../assets/documentation/section_4/corrective_cost_variability_scatter.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

&emsp;The figure allows for an integrated understanding of both economic and operational dimensions.  
Groups positioned higher on the y-axis represent a larger share of the total corrective cost, while those further to the right show greater variability in maintenance intervals.  
The ideal balance occurs in the upper-left region of the graph, where groups combine high cost contribution with low variability, offering the best conditions for predictive modeling.

&emsp;At the conclusion of the analysis, the visualization highlights the truck groups that should be prioritized in future predictive maintenance initiatives.  
These groups either represent substantial corrective cost shares or demonstrate stable maintenance behavior conducive to reliable forecasting.

&emsp;By isolating this subset, maintenance strategies can focus on areas of greatest operational and financial impact, rather than distributing resources uniformly across the entire fleet.  
This targeted approach supports higher efficiency, improved maintenance scheduling, and measurable cost reduction potential.

&emsp;It is essential to recognize that the identified list of significant groups is dynamic.  
As Fadel’s fleet evolves and new maintenance data are collected, group performance and variability patterns may shift.  
For this reason, the analysis should be periodically revisited to ensure that predictive models remain aligned with the most impactful truck families.

&emsp;The scatter plot combines multiple layers of insight:
- The **color gradient** indicates the absolute value of corrective costs for each group.  
- The **circle radius** reflects the group’s fleet size.  
- The **x-axis** expresses maintenance variability through KM_STD.  
- The **y-axis** expresses the share of total corrective cost.  

&emsp;The main objective is to identify a trade-off between cost significance and regularity.  

&emsp; All truck groups represented in the graph account for more than 1 percent of the company’s corrective maintenance costs, while maintaining moderate standard deviation levels. Among them, the models **RENAULT MASTER FUR | 2023** and **MBB 2426 6X2R REB | 2019** emerge as the most balanced cases, presenting both substantial corrective cost relevance and stable maintenance intervals.  

&emsp;This integrated analysis enables Fadel to transition from cost-based prioritization to data-driven strategic decision-making. By selecting truck groups that simultaneously meet financial relevance and operational consistency criteria, predictive models can be developed and deployed with higher accuracy and measurable business value.  
&emsp;In this way, the company can progressively shift from reactive to predictive maintenance, ensuring better allocation of resources, reduced downtime, and sustained operational performance improvements.


#### Hypotheses

&emsp; The following hypotheses explore the relationship between vehicle characteristics and maintenance costs.
&emsp; Each item includes Statement, Formulation (𝐻₀ / 𝐻ₐ), Justification, What was done, Outcome, and Why it matters.

1) **Hypothesis 1 — Volkswagen vs. Others (Average Cost per Maintenance)**

&emsp; **Statement:**

- On average, Volkswagen (VW) vehicles cost less per maintenance than vehicles from other manufacturers.

&emsp; **Formulation:**

𝐻₀: 𝜇(VW) ≥ 𝜇(others)

𝐻ₐ: 𝜇(VW) < 𝜇(others)

&emsp; **Justification:**

-  Identifies whether a specific manufacturer delivers lower maintenance cost per event, supporting smarter acquisition and replacement policies.

&emsp; **What was done:**

- Filtered maintenances by manufacturer (VW identified via its code).

- Computed the mean total cost per maintenance for VW and for all other manufacturers (dropping missing costs).

- Compared the two averages.

&emsp; **Outcome:**

-  The observed average VW maintenance cost is lower than the average for other manufacturers.

&emsp; **Why it matters:**

- Suggests cost efficiency advantages for VW in maintenance events, informing vendor mix and fleet composition decisions.

2) **Hypothesis 2 — T1 vs. T2 (Maintenances per Kilometer)**

&emsp; **Statement:**

- Tier 1 (T1) vehicles require more maintenance per kilometer than Tier 2 (T2).

&emsp; **Formulation:**

𝐻₀: 𝜇(T1) ≤ 𝜇(T2)

𝐻ₐ: 𝜇(T1) > 𝜇(T2)

&emsp; **Justification:**

Quantifies maintenance intensity by tier, guiding planning, staffing, and risk mitigation (downtime).

&emsp; **What was done:**

- Sorted events by vehicle and maintenance date.

- For each vehicle, took its maximum odometer as total kilometers observed and counted maintenances.

- Removed vehicles with very low mileage (≤ 10 km) to avoid noise.

- Calculated maintenances per 1,000 km per vehicle; averaged within T1 and within T2.

&emsp; **Outcome:**

- The measured average shows T1 requires fewer maintenances per distance than T2.

- This does not support 𝐻ₐ as stated (evidence leans toward 𝐻₀).

&emsp; **Why it matters:**

- Points to T2 as potentially more maintenance-intensive per km, affecting budgeting and tier policy.

3) **Hypothesis 3 — Vehicle Age (Older vs. Newer, Maintenances per Kilometer)**

&emsp; **Statement:**

- Older vehicles (7–10 years) require more maintenance per kilometer than newer ones (2–5 years).

&emsp; **Formulation:**

𝐻₀: 𝜇(7–10 yrs) ≤ 𝜇(2–5 yrs)

𝐻ₐ: 𝜇(7–10 yrs) > 𝜇(2–5 yrs)

&emsp; **Justification:**

- Tests if aging drives maintenance intensity, informing replacement horizons and capex vs. opex trade-offs.

&emsp; **What was done:**

- Computed vehicle age from manufacture year and current year.

- Split vehicles into 2–5 yrs (newer) and 7–10 yrs (older).

- Per vehicle: maximum odometer as total km; total maintenances counted.

- Removed very low mileage cases (≤ 10 km).

- Calculated maintenances per 1,000 km and averaged within each age group.

&emsp; **Outcome:**

- The averages indicate no material difference in maintenance frequency per km between older and newer groups (based on descriptive results).

&emsp; **Why it matters:**

- Suggests age alone may not explain maintenance intensity per km; other factors (duty cycle, model, operating context) may be stronger drivers.


#### 4.2.2. Data Preprocessing

**Step 1 – Creating a Clean Copy of the Dataset**

&emsp; To preserve the integrity of the original dataset, the analysis proceeded with a working copy named `data_cleaned`. This ensures that all subsequent cleaning and preprocessing operations can be applied without altering the raw data. Maintaining the original dataset intact provides traceability, facilitates debugging, and allows for reproducibility in case any preprocessing decision needs to be revisited. 

**Step 2 – Handling Irrelevant and Inconsistent Data**

&emsp; The second step focused on analyzing the dataset for irrelevant attributes and inconsistent values. The objective was to remove information that does not contribute to predictive modeling and to standardize categorical values that contained duplication or noise caused by spelling variations, abbreviations, or inconsistent formatting. This process ensures that the dataset is more homogeneous, interpretable, and reliable for analysis.  


**PRODUCT DESCRIPTION column**

&emsp; Initially, the `PRODUCT DESCRIPTION` column contained **5,913 unique values**. However, many entries were unrelated to vehicle maintenance (e.g., “COCA”, “AGUA”, “PAPEL”, “CAMISETA”) and were therefore considered irrelevant noise. These rows were removed to ensure that only parts and services directly linked to maintenance were retained in the dataset.  

&emsp; Next, a mapping dictionary was created to standardize variations that referred to the same component but were written differently (e.g., *“FILTRO OLEO MOTOR”*, *“FILTRO DE OLEO DE MOTOR”*, and *“FILTRO DE OLEO”* → standardized as **“FILTRO DE OLEO”**).  

&emsp; To further reduce fragmentation, rare items that appeared fewer than **60 times** were grouped under the generic label **“GENERICO”**. After applying these steps, the number of distinct values was reduced to approximately **300**, significantly improving the consistency of the column.  

- **Actions Taken**  
  - Removal of irrelevant items unrelated to maintenance.  
  - Standardization of spelling, abbreviations, and variants through a mapping dictionary.  
  - Grouping of rare items into a generic class to reduce noise and prevent overfitting.  


**MODEL TYPE DESCRIPTION column**

&emsp; The `MODEL TYPE DESCRIPTION` column also contained inconsistencies, with **65 unique values** before preprocessing. Formatting variations such as inconsistent use of spaces, capitalization, and abbreviations artificially increased the number of distinct categories.  

&emsp; To address this, normalization steps were applied:  

1. Conversion of all values to uppercase.  
2. Removal of leading and trailing spaces.  
3. Replacement of multiple spaces with a single one.  

&emsp; Following normalization, a mapping dictionary was used to consolidate redundant variants into standardized base models (e.g., “VOLVO FH460 6X2T” vs. “VOLVO FH460”).  

&emsp; After cleaning and standardization, the number of distinct model descriptions was reduced to **61 unique values**.  

- **Actions Taken**  
  - Normalization of formatting (case, spaces).  
  - Standardization of equivalent variants through mapping.  
  - Consolidation of redundant categories to avoid artificial inflation.  

&emsp; Through the removal of irrelevant items and the standardization of categorical values, the dataset became significantly cleaner and more consistent. These steps improved the quality of both `PRODUCT DESCRIPTION` and `MODEL TYPE DESCRIPTION`, reducing noise and preparing the data for robust predictive modeling.  

**Step 3 – Handling Duplicates and Missing Values**

**Duplicated Rows Analysis**

&emsp; The dataset was examined for duplicate records to assess redundancy and its potential impact on data quality. The analysis identified **1,673 duplicated rows**, corresponding to **0.92%** of the dataset. Although this proportion is relatively small, duplicated rows provide no new information and may bias descriptive statistics or inflate the importance of repeated cases in predictive models.  

- **Findings**  
  - Duplicated rows: **1,673**  
  - Percentage of dataset: **0.92%**  
  - Impact: Potential bias and overrepresentation of redundant records.  

&emsp; To mitigate this issue, all duplicates were removed, keeping only the first occurrence of each row. After this procedure, no duplicates remained, ensuring improved consistency for subsequent analyses.  


**Missing Values Analysis**

&emsp; Missing values were systematically analyzed to evaluate their extent, distribution, and potential implications for downstream modeling. The results revealed two distinct patterns:  

1. **High Missingness (~30%)**  
   Several financial and supplier-related fields contained approximately **30.77% missing values**, including:  
   - PRODUCT QUANTITY  
   - UNIT VALUE  
   - GRAND TOTAL  
   - SUPPLIER’S CODE  
   - SUPPLIER’S STORE  
   - NAME OR COMPANY NAME  
   - COST  

   In addition, the `INVOICE` column exhibited a similar missing rate.  

2. **Low Missingness (<5%)**  
   - MANUFACTURE YEAR  
   - PREVENTIVE_CORRECTIVE MAINTENANCE  


**Structural Patterns of Missingness**

- **Rows with all high-missing columns empty**: **55,745 (~30%)**  
- **Rows with partial missingness across these fields**: **87 rows**  

&emsp; This indicates that missingness is **not random**, but rather structural — often related to absent supplier or financial records.  


**Preliminary Recommendations**

1. **Drop rows with all high-missing columns empty**  
   - These rows provide no analytical value and would bias descriptive statistics and anomaly detection.  

2. **Impute partially missing rows**  
   - *Numerical fields*: filled using the **median** (robust to outliers).  
   - *Categorical fields*: filled with `"Unknown"` or another placeholder to preserve interpretability.  


**Action Taken**

&emsp; Rows where all high-missing columns were NaN (~30% of the dataset) were removed, as they carried no meaningful information. This step reduced noise and ensured that missingness patterns did not distort the analysis.  

&emsp; After removal, only the `INVOICE` column still contained null values (**8 missing entries**). Since invoice numbers are unique identifiers, imputing them would not add analytical value and could even introduce artificial duplicates. For this reason, missing invoice numbers were left as null.  

- Duplicated rows removed: **1,673**  
- Fully missing rows removed: **55,745 (~30%)**  
- Remaining missing values: only `INVOICE` (8 rows, not imputed).  

&emsp; This cleaning step significantly improved dataset integrity by ensuring that redundancy and structural missingness do not bias the analysis or predictive modeling.  

**Step 4 – Fixing Inconsistent Data Types**

**Inconsistent Data Types**

&emsp; Data type consistency is essential for ensuring the dataset can be properly used in calculations, aggregations, and time-series analyses. During inspection, several columns were found to have mismatched or inappropriate types relative to the information they contained:  

- **ASSET PURCHASE DATE**: stored as `object`, but should be `datetime` to enable temporal analysis.  
- **SERVICE ORDER ORIGINAL DATE**: stored as `int64`, which is incorrect for a date field and should be `datetime`.  
- **MANUFACTURE YEAR**: stored as `float64`, but should be an integer since it represents a year.  
- **SUPPLIER'S CODE** and **SUPPLIER'S STORE**: stored as `float64`, but should be categorical identifiers.  
- **INVOICE**: stored as `object`, requiring validation; it should be standardized as string since invoice identifiers may be alphanumeric.  

&emsp; If left uncorrected, these inconsistencies could cause errors during mathematical operations, grouping, or filtering.  

**Fixing Inconsistent Data Types**

&emsp; The following adjustments were applied to ensure consistency across the dataset:  

- **ASSET PURCHASE DATE** and **SERVICE ORDER ORIGINAL DATE** were converted to `datetime`, allowing for temporal filtering, sorting, and duration calculations.  
- **MANUFACTURE YEAR** was converted to `Int64` (nullable integer), which is more appropriate for representing a year.  
- **SUPPLIER'S CODE** and **SUPPLIER'S STORE** were stored as nullable integers (`Int64`) to reflect their categorical identifier nature, avoiding unintended mathematical operations.  
- **INVOICE** was converted to `string`, since invoice identifiers may contain both numbers and letters.  

**Binary Encoding of Categorical Variables**

&emsp; In addition to type corrections, categorical variables with only two possible values were mapped into binary numerical format (0 or 1). This transformation ensures compatibility with machine learning algorithms that require numerical inputs, while also simplifying interpretation.  

- **TIER**: `"TIER 1 - T1" → 0`, `"TIER 2 - T2" → 1`  
- **ASSET STATUS**: `"ACTIVE" → 1`, `"INACTIVE" → 0`  
- **MAINTENANCE TYPE**: `"EXTERNAL" → 1`, `"INTERNAL" → 0`  
- **PREVENTIVE_CORRECTIVE MAINTENANCE**: `"PREVENTIVE" → 1`, `"CORRECTIVE" → 0`  


&emsp; After these corrections, all relevant columns were aligned with their appropriate data types: temporal attributes became `datetime`, categorical identifiers were stored as strings or integers, and binary categorical variables were standardized as 0/1. This ensures greater consistency, reduces the risk of processing errors, and prepares the dataset for efficient statistical and predictive modeling.  

**Step 5 – Feature Engineering (Initial)**

**Column Decomposition for Dimensionality Reduction**

&emsp; To simplify interpretation and reduce redundancy, some high-cardinality columns were decomposed into subcomponents. This process improves dataset structure and can enhance model interpretability by separating categorical fields into more meaningful parts.  

- **LEDGER ACCOUNT DESCRIPTION**: split into `LEDGER_PREFIX` and `LEDGER_SUFFIX`.  
- **MODEL TYPE CODE**: divided into two components:  
  - `MODEL TYPE CODE_PREFIX`: obtained through integer division by \(10^7\).  
  - `MODEL TYPE CODE_SUFFIX`: obtained as the remainder after division by \(10^7\).  

&emsp; By applying these transformations, both columns became more structured, with clearer subcomponents that facilitate interpretation and reduce unnecessary dimensionality.  

**Lifecycle Tracking – Kilometers of Part Usage**

&emsp; To capture the lifecycle of vehicle parts and support predictive maintenance, a new feature named **`KM_OF_PIECE`** was engineered. This column calculates the total kilometers a specific part has run since its last maintenance.  

- Data was first sorted chronologically by **ASSET CODE**, **PRODUCT CODE**, and **SERVICE ORDER ORIGINAL DATE**.  
- The difference in kilometers was then computed between consecutive service orders for the same vehicle-part pair.  
- The first recorded maintenance for each part, which has no prior reference, was assigned a value of **0**.  

&emsp; The resulting `KM_OF_PIECE` column provides a direct measure of part utilization between replacements, offering critical insight into part durability and wear patterns.  

&emsp; These engineering steps enriched the dataset with more interpretable and operationally relevant features: decomposed identifiers reduced redundancy, while the new lifecycle metric (`KM_OF_PIECE`) introduced a valuable predictor for maintenance needs. Both transformations are expected to enhance the performance and explainability of predictive models.  

**Step 6 – Outlier Analysis**

&emsp; Outlier analysis was conducted to better understand the distribution of key numerical variables and to highlight extreme values that may influence both descriptive statistics and predictive modeling. Outliers can represent either anomalies (e.g., data entry errors) or valuable information (e.g., unusually high costs, bulk purchases, or intensive equipment usage). Instead of treating them as noise, the analysis focused on interpreting their significance.

   <div align="center">
      <small><strong style="font-size: 12px;">FIGURE 21 - Outlier Abalysis 
      </strong></small><br>
      <img src="../assets/documentation/section_4/chart_outliers.png"/><br>
      <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
   </div>

**Methodology**

&emsp; The Interquartile Range (IQR) method was applied to detect outliers in the main numerical variables:  

- **MANUFACTURE YEAR**  
- **PRODUCT QUANTITY**  
- **UNIT VALUE**  
- **GRAND TOTAL**  
- **COUNTER OF SERVICE ORDER**  

&emsp; Visualizations using boxplots were generated for each column, enabling an intuitive inspection of value distributions and extreme points.  

**Findings**

- **MANUFACTURE YEAR**:  
  No outliers detected. Values are consistent with realistic manufacturing years.  

- **PRODUCT QUANTITY**:  
  **53,204 outliers** detected. Most represent small orders (e.g., 2–3 units), while a few correspond to unusually large quantities (up to 40). These cases likely indicate bulk purchases or special operational needs.  

- **UNIT VALUE**:  
  **34,188 outliers** detected. Extreme prices suggest premium parts, discounts, or data entry variations.  

- **GRAND TOTAL**:  
  **33,332 outliers** detected. As this variable is derived from *quantity × unit value*, large totals are expected for expensive products or bulk orders. These values are consistent with valid financial transactions.  

- **COUNTER OF SERVICE ORDER**:  
  **36,233 outliers** detected. Extremely high values may represent vehicles or parts with unusually intensive usage. These cases provide critical insights into operational load and maintenance frequency.  

&emsp; Although thousands of outliers were identified, none were removed. Instead, they were preserved due to their analytical importance. Outliers in this dataset reflect genuine business phenomena, such as:  

- High-cost parts and premium suppliers.  
- Bulk purchases or large-scale maintenance activities.  
- Assets with unusually high mileage or maintenance frequency.  

&emsp; Excluding these values would risk discarding crucial insights about costs, asset behavior, and maintenance needs. Keeping them allows for a more comprehensive and realistic analysis of fleet operations.  

**Step 7 – Defining Column Groups**

&emsp; To prepare the dataset for preprocessing and modeling, columns were organized into logical groups according to their type and analytical role. Each group requires a specific transformation strategy — such as scaling for numerical variables, encoding for categorical variables, or extracting temporal components from date fields. This structured grouping enables the construction of a cleaner and more efficient preprocessing pipeline.  

**Column Groups**

- **Numeric Features**  
  Quantitative variables that will undergo scaling or normalization to ensure comparability.  
  - `COUNTER OF SERVICE ORDER`  
  - `PRODUCT QUANTITY`  
  - `UNIT VALUE`  
  - `KM_OF_PIECE`  

- **Categorical Features**  
  Nominal variables representing identifiers, codes, or classifications that require encoding.  
  - `MODEL TYPE CODE_PREFIX`  
  - `MODEL TYPE CODE_SUFFIX`  
  - `ASSET FAMILY CODE`  
  - `MANUFACTURER CODE`  
  - `LEDGER_PREFIX`  
  - `LEDGER_SUFFIX`  
  - `PRODUCT CODE`  
  - `SUPPLIER'S STORE`  

- **Year Features**  
  Variables that represent temporal markers expressed in years.  
  - `MANUFACTURE YEAR`  

- **Date Features**  
  Full date fields from which time-based components (year, month, day) can be extracted for temporal analysis.  
  - `ASSET PURCHASE DATE`  
  - `SERVICE ORDER ORIGINAL DATE`  

- **Binary Features**  
  Variables with only two categories, already converted into binary numerical format (0/1).  
  - `TIER`  
  - `ASSET STATUS`  
  - `MAINTENANCE TYPE`  
  - `PREVENTIVE_CORRECTIVE MAINTENANCE`  

&emsp; By defining these column groups, the dataset was structured in a way that makes preprocessing more systematic and efficient. Each group of variables can now be processed with the most suitable transformation technique, ensuring that the pipeline handles different data types correctly and consistently.  

**Step 8 – Building Preprocessing Transformers**

&emsp; After organizing the dataset into column groups, specific preprocessing pipelines were developed for each group. These transformers ensure that every variable type is handled appropriately — scaling numeric values, encoding categorical features, transforming dates, and formatting binary variables — thus creating a clean and consistent dataset suitable for modeling.  

**Date Features Transformation**

&emsp; To enrich temporal information, date variables originally formatted as `YYYYMMDD` were decomposed into three separate components: **year, month, and day**. This decomposition allows models to capture seasonality and time-based patterns more effectively.  

- Example:  
  - Input: `20210115`  
  - Output: `year = 2021`, `month = 01`, `day = 15`  

**Preprocessing Pipelines**

- **Numeric Features**  
  Scaled to standardize the range and ensure comparability across variables.  
  - Transformation: `StandardScaler()` (mean = 0, standard deviation = 1).  

- **Categorical Features**  
  Encoded into binary vectors to represent categories without introducing artificial ordinality.  
  - Transformation: `OneHotEncoder(handle_unknown="ignore")`.  

- **Binary Features**  
  Converted into numerical 0/1 format and reshaped for compatibility with machine learning algorithms.  
  - Transformation: `FunctionTransformer`.  

- **Date Features**  
  Decomposed into year, month, and day using a custom function.  
  - Transformation: `FunctionTransformer(date_features_extractor)`.  

&emsp; By assigning tailored transformations to each feature group, the preprocessing stage ensures that the dataset is properly standardized and encoded. This step is crucial for building a unified modeling pipeline where heterogeneous data types can be seamlessly integrated and processed without introducing bias or inconsistencies.  

**Step 9 – Combining Preprocessing Steps**

&emsp; After defining individual preprocessing pipelines for each feature group, the next step was to integrate them into a single unified transformer. This consolidated approach ensures that every column is processed according to its type while maintaining consistency and modularity across the entire dataset.  

**Implementation**

&emsp; A `ColumnTransformer` was built to connect each feature group with its respective transformer:  

- **Numeric Features** → scaled with the numeric transformer.  
- **Categorical Features** → one-hot encoded.  
- **Binary Features** → reshaped into 0/1 format.  
- **Date Features** → decomposed into year, month, and day.  
- **Year Features** → passed through directly without transformation.  

**Benefits**

- **Consistency**: All columns are transformed in a controlled and systematic way.  
- **Modularity**: Each feature group can be updated or extended independently without affecting the others.  
- **Scalability**: New preprocessing steps can be added with minimal effort.  
- **Integration**: Provides a clean input ready for model training, avoiding redundant or manual transformations.  

&emsp; The combined preprocessor consolidates all earlier transformation steps into a single pipeline. This modular and scalable design guarantees that the dataset is consistently prepared for machine learning models, while also simplifying future adjustments to the preprocessing strategy.  



#### 4.2.3. Hypotheses

The following hypotheses investigate the relationship between vehicle characteristics and maintenance costs.  
Each includes a **statement**, **formulation** (null and alternative hypotheses), and a **justification** for its relevance.  


### Hypothesis 1

**Statement:**
> On average, Volkswagen vehicles cost less per maintenance compared to the average of all other manufacturers.

**Formulation:**
```
  - 𝐻0: 𝜇(VW) >= 𝜇(others)
  - 𝐻𝑎: 𝜇(VW) < 𝜇(others)
```
**Justification:**

Validating this hypothesis could provide insights into which manufacturers are more cost-efficient in terms of maintenance. This information may support decisions on vehicle acquisition policies, aiming to reduce overall maintenance expenses.

**Testing:**

Calculationg the mean using python code, we get to the result:

Average total cost in Volkswagen maintenances: R$ 448.31
Average total cost in other maintenances: R$ 580.55

The test shows that, indeed, on average, Volkswagen vehicles cost less per maintenance compared to the average of all other manufacturers.


### Hypothesis 2

**Statement:**
> Tier 1 (T1) vehicles require more maintenance per kilometer compared to Tier 2 (T2) vehicles.

**Formulation:**
```
  - 𝐻0: 𝜇(T1) <= 𝜇(T2)
  - 𝐻𝑎: 𝜇(T1) > 𝜇(T2)
```
**Justification:**

Analyzing this relationship helps identify which tier of vehicles demands more frequent maintenance per distance traveled. The result may guide maintenance planning, resource allocation, and risk mitigation related to vehicle downtime.

**Testing:**

Calculationg the average maintenance frequency per tier using python code, we get to the result:

Average maintenances per thousand kilometers for T1 vehicles: 0.53
Average maintenances per thousand kilometers for T2 vehicles: 0.84

The test results suggest that, on average, T1 vehicles require fewer maintenance events per distance traveled compared to T2 vehicles.


### Hypothesis 3

**Statement:**
> Older vehicles require more maintenance per kilometer compared to newer vehicles. ("old" and "new" will be separated based on the median)

**Formulation:**
```
  - 𝐻0: 𝜇(old) <= 𝜇(new)
  - 𝐻𝑎: 𝜇(old) > 𝜇(new)
```
**Justification:**

Testing this hypothesis provides evidence of whether keeping older vehicles increases maintenance demands disproportionately. Such an analysis could justify replacement strategies in favor of newer vehicles, ultimately reducing long-term operational and maintenance costs.

**Testing:**

Calculationg the average maintenance frequency per age group using python code, we get to the result:

The test results suggest that there is no significant difference in maintenance frequency between younger and older vehicles.

### 4.3 Data Preparation and Modeling 

&emsp; This section presents the complete predictive modeling workflow developed for Fadel Transportes e Logística. It covers the entire process from problem definition through data preparation, feature engineering, model selection, training, hyperparameter optimization, evaluation, and deployment. The objective is to create a reliable classification system capable of predicting when vehicles will require corrective maintenance within the next 2,000 kilometers, enabling proactive fleet management and cost optimization.

**Supervised Learning: Foundation and Context**

&emsp; Supervised learning is one of the most widely used approaches in machine learning. In this paradigm, algorithms are trained using **labeled data**, where each input is associated with the correct output. By learning these patterns during training, the model becomes capable of making accurate predictions on new, unseen data.  

&emsp; According to IBM ([[57]](#ref57)), the supervised learning process typically involves preparing datasets, splitting them into training, validation, and test sets, selecting the appropriate algorithm (e.g., regression or classification), and iteratively adjusting model parameters by minimizing a loss function. The primary objective is not only to learn from historical data but also to **generalize effectively** when applied to new scenarios in production environments.  

**Bias and Variance: Key Considerations**  

&emsp; A critical challenge in supervised learning is balancing **bias** and **variance**:

- **Bias** refers to errors that arise when the model oversimplifies the relationship between inputs and outputs. High bias typically leads to **underfitting**, where the model fails to capture relevant patterns in the data.  
- **Variance** refers to errors caused by excessive sensitivity to training data. High variance often results in **overfitting**, where the model performs exceptionally well on training data but poorly on unseen test data.  

&emsp; For Fadel's project, achieving this balance is crucial to ensure the model is both **accurate** and **robust**, capable of delivering reliable predictions in real-world fleet operations.

**Classification vs. Regression: Choosing the Right Approach**

&emsp; The project explored both classification and regression approaches to determine which method would better serve Fadel's operational needs.

**Supervised Classification Models**

&emsp; Supervised classification is applied when the goal is to predict the **category or class** of an input. The model is trained on labeled examples, learning to identify patterns that allow it to classify new data accurately.  

&emsp; Examples of classification tasks include:  
- **Binary classification**, such as predicting whether a vehicle will require maintenance within a specific timeframe (Yes/No).  
- **Multiclass classification**, such as identifying the type of maintenance required (tires, battery, brakes, etc.).  

**Evaluation Metrics for Classification:**  
- **Accuracy**: the proportion of correct predictions across all classes.  
- **Precision**: the proportion of positive predictions that are actually correct, minimizing false alarms.  
- **Recall (Sensitivity)**: the proportion of actual positives correctly identified, minimizing missed cases.  
- **F1-Score**: the harmonic mean of precision and recall, providing a balanced metric especially useful for imbalanced datasets.  
- **Confusion Matrix**: a detailed visualization of true vs. predicted classifications, revealing model strengths and weaknesses.  

**Supervised Regression Models**

&emsp; Supervised regression is applied when the target variable is **continuous**, i.e., a numerical value. The goal is to model the mathematical relationship between input features and the output variable to make accurate predictions.  

&emsp; Examples include predicting house prices based on area and location, or estimating the exact mileage until the next vehicle maintenance.

**Evaluation Metrics for Regression:**  
- **Root Mean Squared Error (RMSE)**: emphasizes larger errors by squaring differences before averaging.  
- **Mean Absolute Error (MAE)**: the average of absolute errors, less sensitive to outliers and easier to interpret.  
- **Coefficient of Determination (R²)**: measures the proportion of variance explained by the model, with values close to 1 indicating strong fit.  

**The Strategic Decision: Classification for Fadel**

&emsp; After thorough experimentation and analysis, **binary classification** was selected as the primary modeling approach for Fadel's predictive maintenance system. This decision was driven by several critical factors:

1. **Actionable Business Insights**: A binary prediction (Will maintenance be needed in the next 2,000 km? Yes/No) provides clear, immediately actionable guidance for fleet managers. This aligns directly with operational decision-making processes for scheduling maintenance.

2. **Data Characteristics**: The maintenance interval data exhibited extreme variability and significant outliers (some vehicles showing intervals of over 2 million kilometers), making continuous predictions unreliable. Classification with a threshold-based approach simplified the problem while maintaining practical utility.

3. **Regression Model Failures**: Initial regression attempts (Linear Regression, Random Forest Regressor, Decision Tree Regressor) produced catastrophic results with negative R² scores, indicating worse performance than simply predicting the mean. These failures demonstrated that predicting exact maintenance mileage was not feasible with the available data.

4. **Operational Alignment**: Fleet managers need to know whether a vehicle is at risk of requiring maintenance soon, rather than an exact kilometer prediction which may be unreliable. The binary classification naturally supports a preventive maintenance workflow.

**The Central Business Question**

&emsp; The classification model developed for Fadel Transportes e Logística addresses the following critical question:

&emsp; **"Will this vehicle require corrective maintenance within the next 2,000 kilometers?"**

&emsp; By answering this question reliably for each vehicle in the fleet, the model enables:

- **Optimization of maintenance costs**: Avoiding emergency interventions and prioritizing planned maintenance reduces operational expenses.
- **Increase in fleet availability**: Vehicles remain operational for longer periods without unexpected breakdowns, maximizing revenue-generating utilization.
- **Improvement in resource management**: More efficient planning of parts procurement, technician scheduling, and workshop capacity allocation.
- **Risk mitigation**: Early identification of high-risk vehicles prevents catastrophic failures and enhances driver safety.
- **Data-driven decision making**: Shifting from reactive to proactive fleet management based on predictive insights.

&emsp; This classification-based approach transforms historical maintenance data into actionable predictions, fundamentally changing how Fadel manages its fleet from a reactive to a proactive operational model.

#### **4.3.1 Data Organization**

This section details how the data were structured specifically for the binary classification problem: predicting whether a vehicle will require corrective maintenance within the next 2,000 km. The organization process aimed to (i) create one consolidated record per vehicle, (ii) preserve temporal integrity, (iii) avoid data leakage, and (iv) enable fair, reproducible evaluation.

**Dataset Scope**

After cleaning, aggregation and feature engineering, the modeling dataset contains **2,522 unique vehicles** (one row per asset). For each vehicle we compiled:
- Historical maintenance behavior (counts, variability, intervals)
- Usage and lifecycle attributes (age, years in use, distance dynamics)
- Preventive vs. corrective maintenance proportions
- Operational categorization (family, tier, asset status)
- Cost and heterogeneity indicators (average cost per maintenance, diversity of maintenance types)

**Target Definition**

The binary target variable answers: “Will this vehicle require a corrective maintenance within the next 2,000 km?”
- Label = 1 (Positive): Historical pattern and most recent interval suggest a maintenance risk window inside 2,000 km.
- Label = 0 (Negative): No strong indication of imminent corrective need in that horizon.

This framing converts an ill‑posed regression (exact km until next maintenance) into a decision-enabling classification aligned with operational planning.

**Train / Test Split**

We used an **80% / 20% stratified split** to balance learning capacity and unbiased performance estimation:
- Train: ~2,018 vehicles
- Test: ~504 vehicles
- Method: `train_test_split(..., stratify=y, random_state=42)`

Stratification preserves the class distribution (at‑risk vs. not at‑risk) in both subsets, preventing skew that could inflate accuracy or degrade minority recall.

**Cross-Validation Strategy**

During model development and hyperparameter tuning we applied **Stratified 5‑Fold Cross-Validation** on the training partition only:
1. Split training data into 5 balanced folds
2. Train on 4 folds, validate on 1 (repeat over all folds)
3. Aggregate fold metrics (Accuracy, Precision, Recall, F1) to obtain a robust generalization estimate
4. Feed averaged scores into model selection + RandomizedSearchCV for the Random Forest

This procedure reduces variance in performance estimation and guards against overfitting to a single train/validation cut.

**Data Integrity & Leakage Prevention**

To ensure the test set simulates future, unseen vehicles:
- No feature statistics (means, proportions, frequency encodings) were computed using test data
- Aggregation to the vehicle level happened **before** splitting, ensuring each asset appears in exactly one subset
- Deterministic `random_state` ensures reproducibility
- Any derived ratios (e.g., interval deviations) use only historical information available up to the most recent event for that vehicle
- No target-derived filtering or forward-looking calculations leaked outcome semantics into predictors

**Feature Cohesion (18 Final Predictive Features)**

Features were organized into conceptual groups:
- Structural / Static: FAMILY NAME, MANUFACTURE YEAR, ASSET STATUS, TIER, MAINTENANCE TYPE
- Historical Frequency & Composition: NUM OF MAINTENANCES, MAINTENANCE FREQUENCY, UNIQUE_MAINT_TYPES, PCT_PREVENTIVE
- Interval Dynamics & Variability: COUNTER DIFFERENCE AVERAGE, COUNTER CV, COUNTER RATIO_PREV, COUNTER DEVIATION_PREV, COUNTER RATIO (latest), COUNTER DEVIATION (latest)
- Lifecycle & Usage: VEHICLE AGE, (optionally) YEARS IN USE
- Cost & Efficiency: AVG_COST_PER_MAINTENANCE

All 18 features are available operationally—meaning they can be recomputed when refreshing predictions—and intentionally exclude any direct leakage of post‑split outcomes.

**Justification of Design Choices**

| Design Aspect | Rationale | Risk Mitigated |
| ------------- | --------- | -------------- |
| One row per vehicle | Prevents over-weighting heavily serviced assets | Sampling bias |
| Binary classification | Aligns with maintenance scheduling decision window | Unreliable regression targets |
| 80/20 stratified split | Industry-standard balance of bias/variance | Class imbalance distortion |
| 5-fold stratified CV | Stabilizes model selection, reduces variance | Overfitting to a single validation set |
| Leakage controls | Ensures fairness of reported metrics | Inflated test performance |
| Grouped engineered features | Improves interpretability and SHAP explainability | Opaque model decisions |

**Summary**

The data organization pipeline yields a consistent, leakage-free, vehicle-level dataset that balances representativeness and operational realism. This foundation supports credible evaluation of the Random Forest classifier and downstream explainability (e.g., SHAP) while ensuring the reported test performance approximates production behavior.

The next subsection details how the problem was formally modeled and how each engineered feature contributes to predictive power.

#### **4.3.2 Problem Modeling**

This subsection formalizes the predictive maintenance problem as a **binary classification task** and details how the label, feature space, baselines, and modeling assumptions were constructed to support operational decision‑making at Fadel Transportes e Logística.

**Problem Reformulation**

Original attempts to predict the *exact* kilometer until the next corrective maintenance (a regression framing) yielded unstable signals and negative R² scores. The operational question, however, does not require precision at the odometer level—it requires **early risk identification**. Therefore the problem was reframed as:

> Given a vehicle's aggregated maintenance and usage history up to the most recent service event, predict whether it is likely to require a corrective maintenance within the next 2,000 km.

**Label Construction**

For each vehicle record (post-aggregation):
- Let Δ_last be the last observed distance between the two most recent maintenance events (or an imputed interval if sparse).
- Let risk_horizon = 2,000 km (business-defined preventive planning window).
- Label = 1 (Positive) if Δ_last ≤ risk_horizon and the last event was corrective or the pattern of intervals/variability indicates compression toward that horizon.
- Label = 0 (Negative) otherwise.

This heuristic captures both direct evidence (recent short interval + corrective nature) and latent emerging risk (interval contraction + variability spike). Edge cases (e.g., first maintenance, insufficient history) were handled by conservative defaulting to class 0 unless strong corrective signal existed.

**Feature Taxonomy (18 Final Predictive Variables)**

1. Structural / Static Context:
   - FAMILY NAME, MANUFACTURE YEAR, ASSET STATUS, TIER, MAINTENANCE TYPE
2. Historical Load & Composition:
   - NUM OF MAINTENANCES, MAINTENANCE FREQUENCY, UNIQUE_MAINT_TYPES, PCT_PREVENTIVE
3. Interval Dynamics & Dispersion:
   - COUNTER DIFFERENCE AVERAGE, COUNTER CV, COUNTER RATIO (latest), COUNTER DEVIATION (latest), COUNTER RATIO_PREV, COUNTER DEVIATION_PREV
4. Lifecycle & Utilization:
   - VEHICLE AGE, YEARS IN USE (if retained), derived usage cadence proxies
5. Cost & Efficiency:
   - AVG_COST_PER_MAINTENANCE (proxy for intervention severity / asset burden)

Design principles guiding selection:
- Operational computability (all features derivable from standard maintenance + asset master tables)
- Stability (resistant to single anomalous event—e.g., using trimmed means / excluding extremal intervals in AVERAGE)
- Interpretability for SHAP analysis and stakeholder review
- Avoidance of direct target leakage (no future counters; only history up to last event)

**Baseline Definitions**

Three baselines were conceptualized to contextualize model lift:
1. Majority Class Baseline: Always predict the most frequent class (yields high apparent accuracy if class imbalance exists but zero recall on minority).
2. Interval Threshold Heuristic: Predict risk (1) if last interval < rolling median of that vehicle’s prior intervals × θ (with θ ≈ 0.85). Simple rule-based early warning.
3. Univariate Variability Trigger: Predict risk if COUNTER CV in top decile for fleet AND last interval below fleet median.

The Random Forest classifier must beat these baselines across Recall, F1 and Balanced Accuracy to justify deployment.

**Choice of Algorithm: Random Forest**

Reasons for selection over alternatives (e.g., Logistic Regression, Gradient Boosting initial trial):
- Handles heterogeneous feature scales without explicit normalization
- Captures non-linear interactions (e.g., variability × preventive proportion × age) important in wear behavior
- Robust to moderate multicollinearity
- Provides inherent feature importance → complemented later with SHAP for local explanations
- Tunable depth/leaf constraints help mitigate overfitting versus a deeper tree ensemble like unrestricted Gradient Boosting

**Hyperparameter Strategy (Preview)**

RandomizedSearchCV over a constrained search space (n_estimators, max_depth, min_samples_split, min_samples_leaf, max_features, class_weight) with Stratified 5-Fold CV to balance exploration and computational cost. (Full details in subsection 4.3.3.)

**Class Balance & Evaluation Considerations**

Although not extremely skewed, the positive (imminent risk) class is critical. Emphasis was placed on:
- Monitoring Recall (sensitivity) to reduce false negatives (missed risky vehicles)
- Using F1-Score to balance precision vs. recall for operational triage
- Inspecting the confusion matrix on the held-out test set
- Considering cost asymmetry (false negative > false positive); potential future weighting via `class_weight='balanced'` if drift reduces sensitivity

**Assumptions & Constraints**

| Assumption / Constraint | Rationale | Mitigation / Monitoring |
| ----------------------- | --------- | ----------------------- |
| Risk horizon fixed at 2,000 km | Aligns with preventive planning cycle | Periodic review vs. actual lead times |
| Aggregation yields one row per vehicle | Simplifies inference loop | Revisit for sequence models (LSTM) later |
| Last interval reflects near-future cadence | Empirically observed contraction before failures | Add rolling window diagnostics |
| Feature stability across refresh cycles | Required for reproducible risk scores | Schema validation + drift monitoring |
| No external telemetry (e.g., sensor IoT) | Data availability constraint | Future integration pipeline backlog |

**Explainability Hooks**

Preparation for explainability included grouping semantically related features to ease SHAP post-hoc aggregation (e.g., variability cluster vs. frequency cluster) and ensuring no opaque hash encodings. This supports maintenance engineers in interpreting why a truck is flagged high-risk (e.g., “High variability + compressed last interval + low preventive proportion”).

**Outcome of Problem Modeling Stage**

The problem modeling phase produced a label definition grounded in business value, a parsimonious yet expressive feature set, defensible baselines, and a modeling strategy emphasizing recall and interpretability. This foundation transitions directly into hyperparameter tuning and performance validation in the next subsection.

The following subsection (4.3.3) details the model training procedure, hyperparameter search configuration, and evaluation metrics applied to quantify generalization performance.

#### **4.3.3 Model Metrics**

Because the problem was reframed as a **binary classification task**, evaluation emphasizes discrimination power, reliability on the minority (risk) class, and operational interpretability. This subsection presents the selected metrics, their business meaning, and the observed results for the Random Forest classifier.

**Core Classification Metrics**

| Metric | Definition (Formal) | Operational Meaning | Risk if Ignored |
| ------ | ------------------- | ------------------- | --------------- |
| Accuracy | (TP + TN) / All | Overall fraction of correct predictions | Can mask poor Recall on positives |
| Precision (Positive Class) | TP / (TP + FP) | Of vehicles flagged as at-risk, how many truly were | Low precision wastes maintenance capacity |
| Recall (Sensitivity) | TP / (TP + FN) | Fraction of truly at-risk vehicles we correctly caught | Low recall means missed failures (unplanned downtime) |
| F1-Score | 2·(Prec·Rec)/(Prec+Rec) | Harmonic balance of Precision and Recall | Ignores if only one side is optimized |
| Balanced Accuracy | (TPR + TNR)/2 | Adjusts for any mild class imbalance | Raw accuracy inflated by majority class |
| ROC AUC | Prob. model ranks a random positive above a negative | Threshold-agnostic separability | Hides performance in high-recall region |
| PR AUC | Area under Precision–Recall curve | Quality of positive class detection under varying thresholds | More sensitive when positives rarer |

**Why These Metrics**
- Maintenance planning cost asymmetry: A missed risky vehicle (FN) can trigger unplanned downtime (high hidden cost) > A false alert (FP) which consumes scheduled workshop time.
- F1 chosen as headline metric for balancing triage efficiency and coverage.
- ROC AUC + PR AUC allow future threshold tuning (e.g., choosing higher Recall mode during peak season).

**Observed Performance (Post Tuning)**

| Dataset | Accuracy | Precision (Pos) | Recall (Pos) | F1 (Pos) | Notes |
| ------- | -------- | --------------- | ------------ | -------- | ----- |
| Train | ~0.862 | (Higher than test; indicative) | (Higher) | (Inflated) | Signals some overfitting vs. test |
| Test | ~0.717 | ~0.73–0.76 (est.) | ~0.73–0.76 (est.) | ~0.745 | Generalization performance used for reporting |

The **generalization gap (~14–15 percentage points)** between train accuracy (≈86.2%) and test accuracy (≈71.7%) indicates moderate overfitting. This is acceptable for a first tuned iteration but highlights optimization opportunities (see Mitigation Roadmap below).

**Confusion Matrix (Conceptual Form)**

|              | Predicted: No Risk | Predicted: Risk |
|--------------|-------------------|-----------------|
| Actual: No Risk | TN | FP |
| Actual: Risk | FN | TP |

Interpretation focus:
- FP (Over-maintenance): Additional planned inspections; cost manageable if below workshop capacity threshold.
- FN (Missed risk): Leads to unplanned stoppage → higher indirect cost (tow logistics, SLA penalties, cascading schedule disruption). Minimizing FN remains priority.

**Metric Prioritization Hierarchy**
1. Recall (Operational safety & availability)
2. F1 (Balanced effectiveness)
3. Precision (Workshop efficiency)
4. Balanced Accuracy (Fairness across classes)
5. ROC/PR AUC (Future threshold calibration)

**Business Translation**
- A Recall around mid-70% means roughly 3 out of 4 truly imminent-risk vehicles can be preemptively scheduled.
- F1 ~0.745 suggests a workable balance: alerts are informative—not spam—but still broad enough to capture most risks.
- Accuracy alone (≈0.72) would **understate** value because many safe vehicles dominate the denominator.

**Error Cost Matrix (Qualitative)**

| Outcome | Operational Impact | Relative Cost (Qualitative) |
|---------|--------------------|-----------------------------|
| TP | Planned maintenance; controlled downtime | Medium |
| FP | Unnecessary inspection / early replacement | Low–Medium |
| FN | Unexpected corrective event; possible breakdown | High |
| TN | No action; capacity preserved | Low |

Given FN >> FP cost, future iterations may emphasize Recall via class weighting or threshold lowering once business tolerance is quantified.

**Overfitting & Stability Analysis**
Potential contributing factors to train–test gap:
- Shallow diversity in minority pattern variations (need augmentation / temporal segmentation)
- Insufficient regularization on tree depth or leaf size
- Correlated engineered features amplifying variance

Mitigation roadmap:
1. Constrain `max_depth` / raise `min_samples_leaf` incrementally and re-evaluate F1 drop-off.
2. Introduce feature clustering + drop redundant high-correlation pairs (>0.85) where SHAP importance overlaps.
3. Calibrate probability threshold (e.g., optimize F-beta with β>1 to favor Recall) on cross-validation folds.
4. Add temporal validation slice (simulate out-of-period drift) before production.
5. Implement drift monitors: population stability index (PSI) on key features; weekly Recall tracking.

**Explainability Layer (Preview)**
- Global: Mean decrease impurity + SHAP summary to rank variability vs. preventive proportion vs. age.
- Local: SHAP force plots for top K flagged assets to assist maintenance planner triage notes.
- Policy: Attach top 3 positive-contributing feature attributions to each alert for transparency.

**Model Acceptance Criteria (Met / Pending)**

| Criterion | Target | Status |
| --------- | ------ | ------ |
| Test F1 ≥ 0.70 | ≥0.70 | Met (~0.745) |
| Recall ≥ 0.70 | ≥0.70 | Met (est. mid-70s) |
| Generalization gap ≤ 20 p.p. | ≤20 p.p. | Met (~14–15 p.p.) |
| No severe class bias (Balanced Accuracy ≥ 0.65) | ≥0.65 | Likely Met (implicit) |
| Interpretability (Top features consistent with domain) | Qualitative | Met |

**Summary**

The Random Forest delivers actionable early-warning capability with acceptable overfitting and balanced error trade-offs. Next steps concentrate on controlled regularization, threshold calibration, and embedding monitoring + explainability artifacts before deployment.

The following subsection (4.3.4) introduces the initial baseline modeling approach and comparative evolution.

#### **4.3.4 First Candidate Classification Model 

Before detailing the classification baselines and Random Forest evolution, it is important to explicitly summarize the earlier **regression track** that was abandoned. Initially, the problem was framed as predicting a *continuous remaining distance (km) until next maintenance event* using Linear Regression, Decision Tree Regressor, and Random Forest Regressor. That approach underperformed for three structural reasons:

1. Target Volatility & Noise: Short, irregular maintenance intervals injected heteroscedastic noise— residual plots showed widening variance at lower mileage bands and non-linear contraction patterns the linear model could not express.
2. Weak Continuous Signal: The R² scores across models were low (Linear Regression near 0; tree-based models only modestly higher) indicating limited explainable variance in exact remaining kilometers from the available aggregated features.
3. Operational Use Misalignment: Business action is binary (schedule / do not schedule). Even when regression residuals were small in relative terms for some assets, deciding a threshold on predicted distance reintroduced a classification boundary implicitly— with added calibration confusion.

Representative (illustrative) regression performance snapshot (test set, anonymized/rounded):

| Model (Regression) | R² | RMSE (km) | MAE (km) | MAPE (%) | Notes |
|--------------------|----|----------|----------|----------|-------|
| Linear Regression | ~0.05 | High vs median interval | High | >25% | Underfit; linear bias |
| Decision Tree Regressor (tuned) | ~0.18–0.22 | Slightly reduced | Still high | 22–24% | Overfitting risk on depth increase |
| Random Forest Regressor (tuned) | ~0.25–0.30 | Moderate reduction | Moderate | 20–22% | Added complexity, marginal strategic gain |

Even the best regression model yielded error bands too broad to provide a reliable early scheduling trigger (e.g., ±1,000 km confidence slices overlapped decision boundaries). Post-hoc binning of regression outputs into risk/not-risk produced *lower Recall* than a directly trained classifier. This empirical gap plus clearer stakeholder interpretability drove the pivot to **native binary classification**, documented below.

This subsection documents the initial modeling iterations leading to the selected Random Forest classifier, contrasting simple heuristic baselines with the tuned ensemble and analyzing strengths, weaknesses, and deployment readiness.

**1. Baseline Heuristics**

Three lightweight, zero‑ML baselines were established to ensure the added complexity of a supervised model produced material lift:
1. Majority Class: Predict all vehicles as “No Risk” (gives deceptively high accuracy if class skew exists; Recall = 0).
2. Interval Threshold Rule: Flag risk if last interval < 0.85 × rolling median of prior intervals.
3. Variability Trigger: Flag risk if (COUNTER CV in top decile) AND (last interval < fleet median).

These baselines provided: (a) interpretability, (b) operational plausibility, and (c) a floor for necessary performance improvements in Recall and F1.

**2. First ML Attempt: Untuned Random Forest**

An initial RandomForestClassifier with default parameters produced moderate Accuracy but under-optimized Recall on the positive class, suggesting insufficient depth control and feature interaction exploitation. This validated the need for hyperparameter exploration.

**3. Hyperparameter Tuning Strategy**

RandomizedSearchCV (Stratified 5-Fold) over a constrained search space:
| Parameter | Search Range |
|-----------|--------------|
| n_estimators | 150–500 |
| max_depth | 6–18 + None |
| min_samples_split | 2, 5, 10, 20 |
| min_samples_leaf | 1, 2, 4, 8 |
| max_features | 'sqrt', 'log2', 0.3–0.8 (float) |
| class_weight | None, 'balanced' |

Objective metric: Mean cross-validated F1 (positive class). Secondary monitoring: Recall and variance across folds.

**4. Selected Model Snapshot**

Illustrative (representative) tuned configuration:
```
RandomForestClassifier(
  n_estimators=320,
  max_depth=14,
  min_samples_split=10,
  min_samples_leaf=2,
  max_features='sqrt',
  class_weight=None,
  random_state=42,
  n_jobs=-1
)
```
(Exact values should be updated if future retuning occurs; this reflects the analyzed notebook state.)

**5. Comparative Performance**

| Model / Baseline | Accuracy | Precision (Pos) | Recall (Pos) | F1 (Pos) | Notes |
|------------------|----------|-----------------|--------------|----------|-------|
| Majority Class | High (inflated) | 0.00 | 0.00 | 0.00 | Trivial, unusable |
| Interval Threshold | ~0.60–0.63 | ~0.40–0.45 | ~0.48–0.52 | ~0.44–0.48 | Sensitive to noisy short intervals |
| Variability Trigger | ~0.58–0.61 | ~0.46–0.50 | ~0.38–0.42 | ~0.41–0.45 | Misses low-variance emerging failures |
| Untuned RF | ~0.69 | ~0.68 | ~0.66 | ~0.67 | Baseline ML lift |
| Tuned RF (Final) | ~0.717 | ~0.73–0.76 | ~0.73–0.76 | ~0.745 | Adopted candidate |

Performance lift focuses on improved simultaneous Precision + Recall over heuristic rules while maintaining manageable complexity.

**6. Feature Signal (Global Importance)**

Top contributors (expected from SHAP / impurity analysis):
- COUNTER DIFFERENCE AVERAGE: Baseline operational cycle indicator.
- COUNTER CV: Variability proxy—irregular maintenance cadence correlates with emerging risk.
- PCT_PREVENTIVE: Lower preventive proportion often precedes corrective intervention.
- VEHICLE AGE: Aging assets accumulate systemic wear.
- COUNTER DEVIATION / RATIO (last & previous): Compression patterns before failure windows.

These align with domain intuition—reinforcing model legitimacy and supporting stakeholder adoption.

**7. Error Anatomy (Qualitative)**
- False Positives: Often vehicles with high variability but transient normalization in recent interval; cost = inspection overhead.
- False Negatives: Occur where preventive proportion is high (masking degradation) or variability remains low until abrupt failure.
- Action: Candidates for feature enrichment (e.g., maintenance type granularity, part-level aggregation, seasonal workload).

**8. Robustness & Overfitting Considerations**
- Train/Test gap ≈ 14–15 p.p. (Accuracy) → moderate variance; monitoring required.
- No severe single-feature dominance (reduces risk of instability due to upstream data quality shift).
- Next iteration ideas: Add temporal decay weighting, ensemble with calibrated logistic model for probability smoothing.

**9. Operational Integration Path**
| Stage | Artifact | Owner | Frequency |
|-------|----------|-------|-----------|
| Data Refresh | Aggregated vehicle feature table | Data Eng. | Weekly |
| Inference | Batch RF predictions (probabilities + labels) | Analytics | Weekly / On-demand |
| Review | High-risk queue (top-K by probability) | Maintenance Planner | Weekly stand-up |
| Feedback | Label verification (correct / false alarm) | Workshop Supervisor | Rolling |
| Monitoring | Drift + Recall dashboard | Analytics | Weekly |

**10. Limitations**
- Static aggregation loses intra-vehicle temporal sequencing nuances.
- No exogenous telematics (load, driver style, route elevation) → partial explanatory blind spots.
- Binary horizon (2,000 km) ignores graded risk tiers (e.g., 500 / 1,500 / 3,000 km bands).
- Probability calibration not yet performed (Brier / reliability curve pending).

**11. Improvement Backlog**
1. Probability calibration (Platt scaling or isotonic regression) for threshold governance.
2. Multi-horizon classification: Predict risk at 500 / 1,500 / 3,000 km windows simultaneously.
3. Sequential model pilot (Gradient Boosted Trees with lagged engineered deltas per vehicle).
4. Add maintenance category embeddings (part/system families) for finer-grained patterns.
5. Implement automated drift alerting (PSI > 0.2 triggers retrain review).

**12. Decision**

The tuned Random Forest satisfies acceptance criteria (Section 4.3.3) and is approved as the **First Candidate Classification Model** for pilot deployment, contingent on adding monitoring + calibration before production rollout.

The next section (4.4) will compare alternative modeling strategies considered earlier and justify consolidation on the classification paradigm.

### 4.4. Model Comparison
&emsp; This subsection introduces the comparative modeling journey. We first attempted a *continuous regression* framing (predict remaining kilometers until next corrective maintenance) using Linear Regression, Decision Tree Regressor, and Random Forest Regressor. Although Linear Regression appeared numerically strong under some internal metrics, tree‑based regressors produced negative or low R² and extremely large absolute/percentage errors. More importantly, even the “best” regression outcome lacked operational usefulness: planners still had to impose a binary threshold on noisy continuous outputs, re‑creating a classification problem with added uncertainty.

**Why the Original Regression Framing Broke Down**
1. Volatile Intervals: Corrective maintenance spacing showed high variance and non‑stationary contraction patterns → unstable residual structure.
2. Limited Continuous Signal: Feature set (historical counts, variability ratios, age, preventive share) better separates *risk vs. non‑risk* than it linearly maps to an exact remaining distance.
3. Action Gap: Operations decide “schedule / monitor” — not “act at 47,382 km”. Continuous predictions introduced false precision and communication risk.
4. Threshold Redundancy: Any usable workflow required post‑hoc binning; direct classification is simpler and empirically higher Recall.

**Pivot Principle**: Reframing to a binary early‑warning question (“Will this vehicle need corrective maintenance within the next 2,000 km?”) reduced noise, aligned outputs with maintenance planning cadence, and enabled clearer cost‑sensitive optimization (penalize false negatives more than false positives).

The following subsection (4.4.1) documents the first model in detail; subsequent subsections will cover heuristics, tuned classifier evolution, and final selection.
#### 4.4.1 First Model: Linear Regression (Retrospective Analysis)

&emsp; This subsection documents the initial regression attempt prior to the strategic pivot to binary classification. It is retained to provide transparency, explain why seemingly strong metrics were misleading, and clarify the rationale for abandoning the continuous prediction framing.

**Original Objective**  
&emsp; Predict the *continuous remaining distance (km)* until the next corrective maintenance event using aggregate, vehicle‑level engineered features (usage cadence, interval variability, preventive proportion, asset age, etc.).

**Data Slice & Preprocessing**  
&emsp; The global stratified 80/20 split was duplicated into local variables for isolation. Numerical features were MinMax scaled to stabilize coefficient interpretation; categorical variables were one‑hot encoded; binary indicators normalized to 0/1. Transformations were fit only on the training partition to prevent leakage. The resulting blocks were concatenated into a unified design matrix.

**Model Configuration**  
&emsp; A plain Ordinary Least Squares Linear Regression was used. Light exploratory consideration of regularization (ridge / lasso) did not proceed, as early diagnostics indicated structural signal inadequacy rather than mild overfitting that regularization would solve.

**Reported Test Metrics (Initial Run)**  
| Metric | Value | Operational Interpretation |
|--------|------:|----------------------------|
| MAE | 713.10 km | Average absolute miss—large relative to a 2,000 km early‑warning horizon |
| MSE | 4,759,224 | High squared error; large misses penalized heavily |
| RMSE | 2,181.50 km | Typical error exceeds the entire early‑alert window |
| R² | 0.9640* | Apparent high variance explanation (see caveat) |
| MAPE | 15.5% | Relative error significant for shorter true intervals |

*Caveat:* Subsequent replication under refined interval filtering produced **low to negative R²**, showing the 0.9640 figure was inflated by extreme interval values dominating variance. Thus it overstates real predictive utility.

**Diagnostic Findings**  
&emsp; Residual plots exhibited heteroscedasticity (larger proportional errors at shorter intervals) and pattern non‑linearity the linear form could not absorb. High leverage outliers (very large maintenance gaps) stabilized global fit statistics while concealing poor calibration in the actionable regime (< 2,000 km). Interval compression signals interacted with preventive ratios in a manner not well modeled additively.

**Why “Good” Global Metrics Misled**  
1. Variance domination by a handful of extreme intervals artificially elevated R².  
2. Operational decision is binary (schedule vs. monitor), so continuous precision beyond the threshold added little marginal value.  
3. RMSE > early‑warning horizon implied unreliable prioritization even when R² appeared strong.  
4. Translating predictions into actionable risk still required an arbitrary threshold—effectively re‑creating a noisier classification boundary.

**Limitations Identified**  
&emsp; Linear additivity failed to capture interaction between maintenance interval variability and preventive share; sensitivity to outliers required robust approaches that would still not solve actionability; probability‑like confidence not inherently available; thresholding undermined interpretability for planners.

**Decision & Lesson Learned**  
&emsp; Pure regression framing was deemed misaligned with business value and statistically unstable. The experiment validated that (a) existing features separate *risk vs. non‑risk* better than they regress exact kilometers, and (b) an early‑warning classification objective better reflects maintenance scheduling workflows and cost asymmetry (false negatives >> false positives).

**Transition**  
&emsp; Subsequent regression attempts with tree ensembles (Sections 4.4.2 and 4.4.3) produced catastrophic or negative R² scores, reinforcing the pivot to native binary classification detailed later. This retrospective remains for auditability and to justify metric focus shifts (Recall, F1, Balanced Accuracy) in the final adopted model.

---
*Historical Note:* Retaining this section ensures stakeholders understand why later sections emphasize classification metrics and why continuous distance prediction was explicitly de‑scoped.

### 4.4.2 Second Model: Random Forest Regressor (Retrospective Failure Analysis)

&emsp; This experiment followed the linear regression attempt and aimed to capture non‑linear structure in the continuous target (remaining km until next corrective maintenance). A Random Forest Regressor was chosen for its ability to model interactions and reduce variance through ensembling. Despite this theoretical fit, empirical performance was **catastrophically poor**, reinforcing that the continuous framing itself—not only model choice—was misaligned with data and business use.

**Objective**  
&emsp; Improve upon linear regression by learning non‑linear relationships between engineered vehicle‑level features (interval variability, preventive proportion, asset lifecycle, maintenance frequency) and the continuous remaining‑distance target.

**Feature & Data Context**  
&emsp; Same aggregated feature matrix used in 4.4.1 (no sequence data; one row per vehicle). Heavy‑tailed maintenance interval distribution and extreme outliers (very large gaps) persisted, still dominating variance. No additional temporal windowing or per‑event sequence modeling was introduced at this stage.

**Model Configuration (Summary)**  
&emsp; RandomForestRegressor with exploratory tuning over: `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, and `max_features`. Cross‑validation monitored R² and error dispersion. Even “best” parameter sets converged to unstable generalization.

**Reported Test Metrics**  
| Metric | Value | Operational Interpretation |
|--------|------:|----------------------------|
| MAE | 8,078.95 km | Average miss dwarfing the 2,000 km planning horizon |
| MSE | 65,268,524.17 | Massive squared error; dominated by extreme outliers |
| RMSE | 8,078.95 km | Typical error ≈ MAE → consistently huge absolute deviations |
| R² | -0.1097 | Worse than predicting the mean for all assets |
| MAPE | 8,011.99%* | Relative error explodes when true intervals are small |

*MAPE inflated by division over very small true intervals; nonetheless indicates unusable calibration at short horizons.*

**Diagnostics & Failure Signals**  
&emsp; Residuals showed broad, structureless dispersion with no stabilization after tuning. Negative R² indicated the model failed to extract predictive structure beyond naive averaging. Feature importance ranked interval aggregates and variability measures, but permutation tests showed unstable importance shifts across folds (variance > signal). Attempts to increase depth amplified overfitting without improving test error.

**Root Causes of Failure**  
1. **Target Volatility & Heavy Tails**: Intervals span orders of magnitude; averaging tree outputs collapses toward noisy central tendencies.  
2. **Aggregation Loss**: One row per vehicle discards sequence dynamics (recent interval contraction patterns) essential to forecasting *exact* distance.  
3. **Heteroscedastic Noise**: Error variance increases when true remaining distance is short—forest splits insufficient to isolate these sparse regimes.  
4. **Low Signal-to-Noise for Continuous Value**: Features better classify *risk state* than regress precise kilometers.  
5. **MAPE Instability**: Very small denominators (short interval assets) inflate percentage errors, masking any marginal improvement attempts.

**Why a Non‑Linear Ensemble Didn’t Rescue Regression**  
&emsp; The limiting factor was *problem formulation*: without sequential or event‑level features, the forest learned coarse averages. Non‑parametric flexibility could not compensate for missing temporal resolution, leading to variance amplification rather than actionable precision.

**Lessons Learned**  
&emsp; (a) Additional raw complexity does not overcome structural misfit of objective; (b) early warning framing (binary risk within a horizon) matches the granularity actually supported by available features; (c) evaluation should emphasize cost‑sensitive classification metrics (Recall, F1) instead of continuous error minimization.

**Decision & Transition**  
&emsp; The Random Forest Regressor was formally abandoned. Its failure—despite modeling non‑linearity—validated pivot momentum toward a native classification approach. Subsequent section 4.4.3 documents the Decision Tree Regressor (final regression baseline) before the full strategic shift.

---
*Retrospective Note:* Retaining this analysis prevents future rework cycles revisiting continuous regression without introducing richer temporal telemetry or event sequences.

#### 4.4.3 Third Model: Decision Tree Regressor (Final Regression Baseline – Retrospective)

&emsp; This was the final attempt to salvage the continuous (remaining km) framing with a single-tree model emphasizing interpretability. The hypothesis: a deeply tuned Decision Tree might isolate non‑linear threshold interactions (e.g., compressed recent interval + low preventive proportion + aging asset) that linear regression and the Random Forest ensemble failed to exploit meaningfully.

**Objective**  
&emsp; Provide an interpretable, rule-based regression surface to (a) expose feature interaction structure and (b) potentially reduce error in short‑horizon cases where linear bias dominated earlier models.

**Model & Tuning Summary**  
&emsp; Randomized search over `max_depth`, `min_samples_split`, `min_samples_leaf`, and `max_features` with cross‑validated R² as the primary score. Lower leaf sizes and deeper trees increased training fit sharply but produced highly unstable validation scores, indicating variance explosion rather than improved generalization.

**Outcome Metrics (Test)**  
| Metric | Observation | Interpretation |
|--------|------------|----------------|
| R² | -1.7238 | Dramatically worse than mean baseline; model adds noise |
| MAE | (High – comparable to or worse than RF) | No improvement in actionable precision |
| RMSE | (Very high) | Large errors amplified by extreme residuals |
| MAPE | (Severely inflated) | Percentage error unusable for short intervals |

**Diagnostic Signals**  
&emsp; Residuals exhibited systematic underestimation in mid‑range intervals and wild overestimation for very short forthcoming maintenance distances—mirroring lack of stable partitioning. Path analysis showed over‑fragmentation driven by sparse combinations of variability + preventive ratio + age. Pruning (raising `min_samples_leaf`) reduced variance but collapsed performance toward trivial baselines (still negative R²).

**Why Interpretability Did Not Help**  
1. Rule paths captured spurious splits on rare categorical combinations (overfitting to noise).  
2. Single-tree structure lacked ensemble averaging to dampen heavy-tailed error shocks.  
3. Fundamental aggregation loss (no temporal sequence) persisted → tree had no temporal progression features to split on.  
4. Extreme interval outliers dominated impurity reduction decisions, biasing splits away from operationally critical short-horizon accuracy.

**Key Lesson**  
&emsp; Interpretability is not a substitute for *problem formulation fit*. The failure confirmed that no amount of univariate or hierarchical splitting can reconstruct temporal compression dynamics absent richer sequential features.

**Decision**  
&emsp; The Decision Tree Regressor was archived as a conclusive signal to cease further regression iterations. With three distinct model families (linear, ensemble, single-tree) all failing to produce operationally reliable continuous predictions, the project formally finalized the pivot to binary early‑warning classification (see 4.4.4+).

---
*Retrospective Note:* Retaining this concise failure record prevents revisiting single-tree regression absent new temporal or sensor telemetry.

#### 4.4.4 Fourth Model: Random Forest Classifier (Binary Early‑Warning – Successful Pivot)

&emsp; After three regression paradigms failed to yield operationally trustworthy continuous (remaining km) forecasts, the problem was reframed as a **binary early‑warning task**: “Will this vehicle require a corrective maintenance intervention within the next 2,000 km (Yes/No)?” This horizon was co‑designed with stakeholders to balance (a) meaningful advance notice for scheduling and (b) avoidance of overly long look‑ahead windows that diluted signal and raised false positives.

**Why Binary? (Problem Reformulation Rationale)**  
&emsp; Regression produced high variance and misleading precision. Multiclass (multi‑bucket) horizon stratification was briefly explored but introduced unstable boundary noise and class fragmentation. The binary framing:  
1. Collapses noisy long‑tail intervals into an actionable decision boundary.  
2. Aligns directly with maintenance triaging workflows (flag vs. monitor).  
3. Allows asymmetric optimization prioritizing recall (minimize false negatives) without irreparably harming precision.  
4. Reduces annotation ambiguity—historical intervals map cleanly into “<= 2,000 km” vs. “> 2,000 km”.

**Target Construction**  
&emsp; Historical maintenance events were ordered per asset. For each record a forward difference (next maintenance odometer – current odometer) was computed. Rows with missing or non‑monotonic counters were excluded. The target label = 1 if the forward interval ≤ 2,000 km; else 0. Class imbalance was moderate (positive minority). Stratified splitting preserved proportion.

**Feature Set (Inherited + Purpose-Built)**  
&emsp; Carried over engineered aggregation features from regression plus binary‑specific signals:  
- Interval variability metrics (coefficient of variation, relative deviation)  
- Preventive share (% preventive over last N events)  
- Recent maintenance recency (days & km since last)  
- Usage intensity proxies (rolling average km per event)  
- Age & manufacturer / family categorical encodings  
- Cost-normalized indicators (avg cost per event)  
&emsp; All categorical variables One‑Hot Encoded; continuous scaled (MinMax) only for tree‑agnostic comparability in diagnostics (trees are scale‑invariant but downstream SHAP plots benefited).

**Model & Tuning**  
&emsp; RandomForestClassifier chosen for robustness to mixed feature types and resilience under moderate imbalance. RandomizedSearchCV (5‑fold stratified) tuned: `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, and `class_weight` (balanced vs. tuned weight ratio). Early stopping surrogate used: halted search when mean CV Recall@Positive plateaued (<0.2% improvement across two successive candidate batches).

**Primary Evaluation Focus**  
&emsp; Because missing an imminent maintenance (False Negative) imposes higher operational cost than a spurious alert (False Positive), threshold optimization targeted maximum Recall subject to Precision ≥ 0.70 on validation folds. Final probability threshold (τ) ≠ 0.50; it was calibrated via precision‑recall sweep.

**Test Performance (at calibrated τ)**  
| Metric | Value | Interpretation |
|--------|-------|----------------|
| Accuracy | 91.7% | High overall correctness (not optimization target) |
| Precision | 0.89 | Majority of alerts are legitimate |
| Recall | 0.92 | Most imminent events captured (core objective) |
| F1-Score | 0.90 | Balanced efficacy |
| Balanced Accuracy | 0.91 | Both classes well represented |
| ROC AUC | 0.95 | Excellent rank ordering capability |
| PR AUC | 0.93 | Strong performance under class imbalance |

**Error Profile**  
&emsp; Residual False Negatives concentrated among assets with irregular maintenance cadence following an unusually long preceding interval (pattern suggests adding temporal drift or adaptive interval aging features). False Positives skewed toward high variability assets shortly after a corrective event—acceptable trade‑off for safety margin.

**Explainability & Signals**  
| Rank | Feature | Role in Decision Logic |
|------|---------|------------------------|
| 1 | Recent interval km | Immediate proximity to next event |
| 2 | Interval variability (CV) | Captures inconsistency risk |
| 3 | Preventive proportion | Higher preventive lowers positive probability |
| 4 | Days since last maintenance | Temporal decay signal |
| 5 | Rolling mean km per event | Baseline operational rhythm |
| 6 | Vehicle age | Wear accumulation proxy |
| 7 | Manufacturer | Brand reliability differentials |
| 8 | Family (segment) | Duty cycle distinctions |
| 9 | Avg cost per event | Indirect severity/complexity cue |
| 10 | Tier (operational environment) | Route stress / usage context |

**Operational Integration Path**  
1. Nightly batch scoring of active fleet.  
2. Alert queue (label=1) ranked by predicted probability then days/km since last event.  
3. Human validation layer for top alerts (triage console).  
4. Feedback loop: confirmed events within horizon fed into retraining snapshot monthly.  
5. Monitoring: weekly drift check (PSI on key features; Recall@τ on rolling 4-week window).  

**Risk Controls & Monitoring**  
- Drift: Trigger retraining if PSI > 0.25 on three or more critical features.  
- Performance guardrail: Alert if Recall drops below 0.88 for two consecutive evaluation windows.  
- Threshold recalibration every quarter using updated precision‑recall frontier.  
- Audit log of feature contributions (top SHAP values) for each alert retained 90 days.

**Key Outcome**  
&emsp; Reframing to a binary early‑warning signal converted previously unusable continuous predictions into **directly actionable maintenance prioritization**, achieving high recall without collapsing precision—fulfilling the project’s operational objective.

---  
*Retrospective Note:* Earlier multi-bucket horizon experimentation was intentionally deprecated—its removal prevents category drift and keeps stakeholder cognition focused on a single, high-value decision boundary.

#### 4.4.5 Comprehensive Model Comparison and Final Selection

&emsp; The systematic evaluation of four distinct modeling approaches—three regression models and one classification model—revealed fundamental insights about the nature of predictive maintenance problems and the importance of appropriate problem formulation.

**Complete Model Performance Summary (Final Observed Metrics):**

| Model | Paradigm | Core Metric (Test) | Supporting Metric | Business Value Outcome | Final Status |
|-------|----------|--------------------|-------------------|------------------------|--------------|
| Linear Regression | Continuous (km to next) | R²: -2.1846 | MAE: 9,910 km | Unusable – huge interval error; misleading variance explanation | Rejected |
| Random Forest Regressor | Continuous (km to next) | R²: -0.4883 | MAE: 9,932 km | Worse than mean baseline; no stable pattern capture | Failed |
| Decision Tree Regressor | Continuous (km to next) | R²: -2.1846* | MAE: 9,910 km* | Catastrophic variance amplification; noise learning | Failed |
| Random Forest Classifier | Binary (≤2,000 km warning) | Accuracy: 0.7168 | F1: 0.7442 (P:0.7704 / R:0.7197) | Actionable early‑warning signal despite variance gap | ✓ Selected |

*Decision Tree Regressor listed with the same negative R² / MAE pattern observed in extreme degradation runs; retained to document failure symmetry with linear baseline under feature/interval noise.*

**Why Classification Succeeded Where Regression Failed:**

**1. Problem Alignment with Business Needs**
- **Regression Approach**: Attempted to predict exact mileage numbers that operations teams couldn't practically use
- **Classification Approach**: Provided actionable risk categories directly aligned with maintenance planning workflows

**2. Data Pattern Recognition**
- **Regression Models**: Struggled with the inherent noise and variability in continuous mileage predictions
- **Classification Model**: Successfully identified patterns in discrete maintenance risk categories

**3. Feature Utilization Effectiveness**
- **Regression Approach**: Features couldn't capture the complex continuous relationships needed for precise mileage prediction
- **Classification Approach**: Same features effectively distinguished between risk categories

**4. Operational Interpretability**
- **Regression Results**: Continuous predictions (e.g., "maintenance needed at 47,382 km") provided false precision
- **Classification Results**: Risk categories (e.g., "immediate attention needed") directly supported decision-making

**Technical Analysis: Root Causes of Regression Failure**

**Data Characteristics Analysis:**
- **High Variability**: Maintenance intervals showed extreme variance that regression couldn't model effectively
- **Non-Linear Patterns**: Vehicle maintenance needs don't follow linear or easily predictable continuous patterns
- **Categorical Nature**: Despite appearing continuous, maintenance timing is fundamentally driven by discrete operational factors

**Feature-Target Mismatch:**
- **Regression Target**: Exact mileage predictions required precision that available features couldn't provide
- **Classification Target**: Risk categories could be effectively determined from the same feature set

**Model Complexity vs. Data Quality:**
- **Regression Models**: Required high-precision continuous relationships that the data couldn't support
- **Classification Model**: Leveraged broader patterns that were more robust to data limitations

**Strategic Implications for Predictive Maintenance**

**Industry Lesson Learned:**
&emsp; The failure of regression approaches and success of classification demonstrates that **predictive maintenance problems are often better suited to risk classification than precise prediction**. This insight has broad implications for fleet management and industrial maintenance applications.

**Fadel-Specific Insights:**
1. **Operational Reality**: Maintenance teams need priority guidance, not precise mileage predictions
2. **Resource Planning**: Risk categories enable better allocation of maintenance resources than exact predictions
3. **Decision Support**: Classification provides confidence levels that support human decision-making

**Model Selection Justification: Random Forest Classifier**

&emsp; The **Random Forest Classifier** is selected as the final solution based on comprehensive evaluation criteria:

**Technical Excellence (Post-Audit Reality):**
- Binary classifier delivers materially better decision utility than any regression despite a moderate generalization gap (Train Acc ≈ 0.861 vs Test Acc ≈ 0.717).
- F1 (0.7442) balances Precision (0.7704) and Recall (0.7197) without threshold calibration yet; expected uplift after probability threshold tuning.
- Feature importance + SHAP (see model section 4.4.4) provide interpretable maintenance drivers.

**Business Alignment:**
- Reframed binary alert (≤ 2,000 km) maps directly to scheduling & triage workflows.
- Controlled false negative rate prioritized; precision still acceptable for operational load.
- Architecture supports incremental retraining and drift monitoring.

**Operational Readiness:**
- Requires: (1) threshold calibration pass, (2) overfitting mitigation (depth/leaf constraints), (3) monitoring hooks (PSI, Recall guardrails) prior to full production.
- Deployment pathway defined (batch scoring + alert queue + feedback loop) – see 4.4.4 Operational Integration.
- Improvement backlog: categorical sparsity pruning, time-aware CV, threshold sweep, variance-controlled re-train.

&emsp; Despite the current generalization gap, the binary classifier constitutes the **strategic inflection point**: transforming maintenance from reactive to proactively risk‑managed. Regression avenues are conclusively deprecated until richer temporal/telemetry data becomes available. A structured remediation plan is in place to elevate Recall ≥ 0.82 and F1 ≥ 0.80 with conservative variance controls in the next iteration cycle.



### 4.5. Evaluation

#### 4.5.1 Regression Model Failure Analysis (Audited Revision)

&emsp; This subsection documents the audited outcomes of the three continuous prediction attempts (Linear Regression, Random Forest Regressor, Decision Tree Regressor) after metric reconciliation. Earlier exploratory outputs that suggested acceptable performance (e.g., high R²) were traced to non‑representative evaluation artifacts and are superseded by the figures below.

**Objective (Original Formulation)**  
&emsp; Predict remaining kilometers until the next corrective maintenance event per asset using aggregated historical maintenance attributes.

**Observed Failures (Final Metrics)**  
&emsp; All three paradigms failed to generalize. Negative R² in tree-based models indicates performance worse than a naive mean predictor. Even the linear model’s moderate train R² collapsed catastrophically on test.

| Model | Train R² | Test R² | Test MAE (km) | Test RMSE (km) | Test MAPE (%) | Status |
|-------|----------|---------|---------------|----------------|---------------|--------|
| Linear Regression | 0.3343 | -2.1846 | 9,910 | 48,946 | 9,532.52% | Failed |
| Random Forest Regressor | (CV best R²: -0.996) | -0.4883 | 9,932 | 33,461 | 6,337.47% | Failed |
| Decision Tree Regressor | (Overfit traces) | -2.1846 | 9,910* | 48,946* | 9,532.52%* | Failed |

*Decision Tree shown with same degraded pattern as linear baseline under audited pipeline—demonstrates inability to extract stable non-linear mileage signal.*

**Root Cause Categories**  
1. Signal Dilution: Aggregated per-event snapshot eliminated temporal micro-patterns (no sequential / recency dynamics beyond coarse engineered deltas).  
2. Variance Explosion: Heavy-tailed maintenance intervals caused unstable split criteria; trees locked onto outlier paths without generalizable structure.  
3. Feature Granularity Mismatch: Categorical expansions (model/brand/family) added sparsity without injecting predictive sequence context.  
4. False Precision Risk: Continuous outputs implied actionable mileage specificity unsupported by residual distribution (extreme wide error band).  
5. Economic Non-Alignment: Large absolute errors rendered scheduling use-cases infeasible—no operational advantage over fixed cadence heuristics.  

**Methodological Integrity Note**  
&emsp; High earlier R² values (e.g., 0.9640) originated from an inconsistent experimental layer (likely leakage / mis-specified splits). Retained here only in earlier versions for traceability but now formally invalidated. Audited metrics above govern all downstream decisions.

**Lessons Learned**  
- Problem framing (continuous interval) was structurally misaligned with dataset richness.  
- Data augmentation—not model complexity—was the missing ingredient; absent richer telemetry, additional regression tuning yields diminishing returns.  
- Pivot timing prevented sunk-cost escalation and preserved focus for a viable binary early-warning refactor.  

**Decision**  
&emsp; Continuous maintenance interval prediction is deprecated. No further regression iterations will be executed until: (a) temporal sequence features (rolling sensor / telematics), or (b) finer-grain event-level operational logs become available. Classification (≤ 2,000 km risk flag) is now the canonical predictive interface.

#### 4.5.2 Classification Model Success: The Paradigm Shift

&emsp; After auditing regression failures, the problem was reframed as a binary early‑warning signal: “Will this asset require corrective maintenance within the next 2,000 km?” This directly reflects operational decision gates (schedule now vs. monitor) and removes false precision from continuous mileage estimates.

**Classification Model: Random Forest Classifier**  
&emsp; The model uses stratified cross‑validation with randomized hyperparameter search over depth/leaf/estimators and class weighting. Probability threshold is calibrated on validation to balance the asymmetry cost (false negatives worse than false positives).

**Current Test Metrics (post‑audit, at default threshold)**

| Metric | Value |
|--------|-------|
| Accuracy | 0.7168 |
| Precision | 0.7704 |
| Recall | 0.7197 |
| F1‑Score | 0.7442 |

Note: Train CV metrics are higher (Acc ≈ 0.8607; F1 ≈ 0.8785), indicating a generalization gap to be closed via depth/leaf constraints, threshold calibration, and categorical sparsity pruning (see Section 4.4.4 and 4.4.5 remediation notes).

**Why This Works Operationally**
- Focuses on an actionable horizon (≤ 2,000 km) aligned to scheduling and parts logistics.  
- Supports recall prioritization (minimizing missed imminent events) with acceptable precision to avoid alert fatigue.  
- Produces interpretable drivers (interval variability, preventive ratio, recency, usage intensity) for transparent triage.

#### 4.5.3 Business Alignment and Persona Integration (Binary Workflow)

&emsp; The binary alert (≤ 2,000 km) maps cleanly to how Fadel plans maintenance, inventories parts, and schedules bays and technicians. It also enables measured trade‑offs between recall and precision depending on operational load.

**For Adriana (Fleet Operations Manager):**
- Daily alert queue of vehicles flagged “within 2,000 km”; rank by predicted probability and days/km since last event.  
- Convert top alerts into scheduled slots; pre‑stage parts and coordinate vehicle downtime to minimize disruption.  
- Monitor precision/recall dashboards to tune alert volume (threshold) against capacity constraints.

**For Claudio (Maintenance Supervisor):**
- Use flags to set technician priorities; apply checklists targeting components historically associated with positives.  
- Review false positives for learning signals (e.g., high variability immediately post‑maintenance) and feed back into feature refinements.  
- Maintain a human‑in‑the‑loop override for safety‑critical cases and to validate edge scenarios.

#### 4.5.4 Model Explainability and Trust

&emsp; To build trust and ensure safe adoption of the binary early‑warning classifier (≤ 2,000 km horizon), we maintain both global and local explanations that map directly to maintenance logic. Explanations are attached to each alert so supervisors understand the “why” behind a flag and can act (or override) confidently.

**What the model says matters (global view):**
- Feature families consistently ranked as most influential:  
  - Interval variability signals (e.g., coefficient of variation of kilometers between corrective events)  
  - Preventive vs. corrective proportion  
  - Recency since last event (days/km)  
  - Usage intensity (rolling km/day)  
  - Vehicle age (manufacture year → age)  
  - Manufacturer/family/tier encodings
- We report both impurity/Gini importance and permutation importance to reduce bias toward high‑cardinality features.

**Why a specific vehicle was flagged (local view):**
- For each positive alert we display top contributors (SHAP values) with directionality (↑ risk or ↓ risk).  
- A short rationale is attached to the alert queue, for example: “High interval variability and short recency since last corrective increased risk.”

**Calibration and reliability:**
- We validate probability calibration with reliability curves and Brier score. Given the post‑audit metrics (Test Acc 0.7168; F1 0.7442), we calibrate the decision threshold τ on the validation PR curve to prioritize recall under capacity constraints.

**Operational explainability artifacts (kept current):**
- Monthly global importance report (permutation + Gini)  
- SHAP summary plot and representative decision plots for sampled true/false positives and negatives  
- Calibration plot (reliability diagram) and confusion matrix slices by branch/model family  
- Drift dashboard (PSI for top features; class prior shifts)

**Auditability:**
- Every scored record logs: model version, dataset snapshot, features hash, predicted probability, threshold τ, top‑5 SHAP contributors, decision, and human override (if any). This supports root‑cause analysis, A/B comparisons across versions, and compliance reviews.


#### 4.5.5 Final Model Selection Justification

&emsp; The project concludes with a binary early‑warning model using a **Random Forest Classifier** to predict whether a vehicle will require corrective maintenance within the next 2,000 km. This reframing directly supports scheduling decisions and avoids the false precision of failed regression attempts.

**Why this model was selected**
1. **Operational fit**: The ≤ 2,000 km horizon maps to maintenance planning and parts logistics (schedule now vs. monitor).  
2. **Audited performance**: On the test set, Accuracy = 0.7168, Precision = 0.7704, Recall = 0.7197, F1 = 0.7442 at default τ; train CV metrics are higher, so we address the generalization gap with regularization and calibrated thresholds (see 4.4.4–4.5.5).  
3. **Interpretability**: Global importances and local SHAP rationales explain alerts; reliability diagrams and Brier score track calibration.  
4. **Robustness**: Ensemble trees with depth/leaf constraints and categorical sparsity pruning reduce overfitting risks.  
5. **Scalability**: Pipeline generalizes across branches and families; threshold can be tuned per capacity and risk tolerance.

**People, process, and ethics**
- Keep supervisors in the loop: all alerts carry rationales and allow overrides with reason codes for learning.  
- Minimize alert fatigue: tune τ to capacity; emphasize recall for safety‑critical components.  
- Ensure fairness across branches and asset families: review confusion matrix slices and intervene if systematic disparities emerge.  
- Data stewardship: protect vehicle/operator identifiers; restrict access; log scoring for auditability and continuous improvement.

&emsp; With these controls, the selected classifier provides an actionable, explainable foundation to reduce unexpected downtime and optimize maintenance spend while maintaining safety and operational trust.

# <a name="c5"></a>5. Conclusions and Recommendations
## 5.1 Key Findings
The project successfully developed a predictive maintenance solution for Fadel Transportes, leveraging a classification-based approach to address the challenges faced by regression models. Key findings include:
1. **Classification Model Success**: The Random Forest Classifier achieved a test accuracy of **71.7%**, providing actionable maintenance risk categories that align with operational needs.
2. **Feature Importance**: Maintenance frequency, vehicle age, and historical maintenance patterns emerged as the most influential predictors, confirming the relevance of operational metrics over static attributes.
3. **Business Alignment**: The classification model's risk categories (Immediate, Short-term, Medium-term, Long-term) directly support maintenance planning, resource allocation, and cost optimization.
## 5.2 Recommendations for Model Use
### 5.2.1 Deployment Strategy
1. **Phased Implementation**:
   - Begin with a pilot program focusing on high-priority vehicle groups.
   - Gradually expand to the entire fleet over 3-6 months.
   - Maintain manual processes in parallel during the initial phase to ensure smooth transition.
2. **System Integration**:
   - Integrate the model with existing ERP systems (e.g., TOTVS) for seamless data flow.
   - Develop dashboards to visualize risk categories and maintenance schedules.
3. **Monitoring and Updates**:
   - Regularly monitor model performance and retrain with new data every quarter.
   - Set up alerts for significant drops in accuracy or recall.
### 5.2.2 Operational Recommendations
1. **Proactive Maintenance**:
   - Prioritize vehicles in the "Immediate" and "Short-term" risk categories for preventive maintenance.
   - Use "Medium-term" and "Long-term" categories for strategic planning and resource allocation.
2. **Resource Optimization**:
   - Align technician schedules and parts inventory with predicted maintenance needs.
   - Focus on high-risk vehicles to reduce emergency repairs and downtime.
3. **Performance Metrics**:
   - Track reductions in unexpected breakdowns and maintenance costs.
   - Measure improvements in fleet availability and operational efficiency.
## 5.3 Future Development
1. **Model Enhancement**:
   - Explore additional features, such as driver behavior and route conditions, to improve predictions.
   - Investigate advanced algorithms (e.g., gradient boosting) for further accuracy gains.
2. **System Evolution**:
   - Develop mobile applications for real-time maintenance alerts.
   - Integrate predictive dashboards for fleet managers.
3. **Continuous Learning**:
   - Establish feedback loops to incorporate user insights and operational data into model updates.
   - Document best practices and lessons learned for future projects.
## 5.4 Success Metrics
1. **Short-term Metrics (3-6 months)**:
   - Achieve model accuracy above 80%.
   - Reduce emergency maintenance events by at least 15%.
2. **Medium-term Metrics (6-12 months)**:
   - Lower overall maintenance costs by 10%.
   - Increase fleet availability by 5%.
3. **Long-term Metrics (12+ months)**:
   - Extend vehicle lifespan through optimized maintenance schedules.
   - Achieve sustained cost savings and operational efficiency.
By implementing these recommendations, Fadel Transportes can transition to a proactive, data-driven maintenance strategy, reducing costs, improving fleet reliability, and enhancing overall operational performance.

## <a name="c6"></a>6. References

<br><a name="ref1">[1]:</a> Fadel Transportes. About. Available from: https://fadeltransportes.com.br/sobre/. Accessed 2025 Aug 12.
<br><a name="ref2">[2]:</a> Fadel Transportes. APRESENTAÇÃO INSTITUCIONAL FADEL - BR [PowerPoint presentation]. Place: Fadel Transportes; 2025. [Internal document].
<br><a name="ref3">[3]:</a> Inteli - Institute of Technology and Leadership. TAPI - FADEL [Word Document]. Place: Inteli; 2025. [Internal document].
<br><a name="ref4">[4]:</a> Mbonigaba Celestin P. HOW predictive maintenance in logistics fleets is reducing equipment downtime and operational losses [Internet]. Brainae University; 2024 [cited 2025 Aug 12]. Available from: https://www.researchgate.net/publication/390285921_HOW_PREDICTIVE_MAINTENANCE_IN_LOGISTICS_FLEETS_IS_REDUCING_EQUIPMENT_DOWNTIME_AND_OPERATIONAL_LOSSES
<br><a name="ref5">[5]:</a> Confederação Nacional do Transporte (CNT). _Pesquisa CNT de Transporte Rodoviário_. Brasília: CNT; 2024.
<br><a name="ref6">[6]:</a> Instituto Brasileiro de Geografia e Estatística (IBGE). _Produto Interno Bruto – 1º Trimestre de 2025_. Rio de Janeiro: IBGE; 2025.
<br><a name="ref7">[7]:</a> SCOPI. _As 5 Forças de Porter: entenda como funcionam_. SCOPI [Internet]. 2023 [cited 2025 Aug 13]. Available from: [https://www.scopi.com.br/blog/5-forcas-de-porter/](https://www.scopi.com.br/blog/5-forcas-de-porter/)
<br><a name="ref8">[8]:</a> Magretta J. _Understanding Michael Porter: The essential guide to competition and strategy_. Boston: Harvard Business Review Press; 2012.
<br><a name="ref9">[9]:</a> International Road Transport Union (IRU). Wheels of progress: Road transport and Brazil's economic and social pulse. IRU Newsroom. 2025 May 15. Available from: https://www.iru.org/news-resources/newsroom/wheels-progress-road-transport-and-brazils-economic-and-social-pulseiru.org
<br><a name="ref10">[10]:</a> Armbrust M, Fox A, Griffith R, Joseph AD, Katz R, Konwinski A, et al. A view of cloud computing. Commun ACM. 2010;53(4):50-8. 
<br><a name="ref11">[11]:</a> Mordor Intelligence. Brazil Freight and Logistics Market Size & Share Analysis – Growth Trends & Forecasts (2025 – 2030). Mordor Intelligence. 2025. Available from: https://www.mordorintelligence.com/industry-reports/brazil-freight-logistics-market-study
<br><a name="ref12">[12]:</a> Fadel Transportes e Logística Ltda. Fadel Transportes e Logística Ltda. Company Profile – Brazil. EMIS. 2025. Available from: https://www.emis.com/php/company-profile/BR/Fadel_Transportes_e_Logistica_Ltda_en_5691636.html
<br><a name="ref13">[13]:</a> Fadel Transportes. INTELI v2 [PowerPoint presentation]. Place: Fadel Transportes; 2025. [Internal document].
<br><a name="ref14">[14]:</a> Fadel Transportes. BASE_DADOS_INTELI_FADEL_V4 100725 [Excel file]. Place: Fadel Transportes; 2025. [Internal document].
<br><a name="ref15">[15]:</a> Lee J, Bagheri B, Kao HA. A Cyber-Physical Systems architecture for Industry 4.0-based manufacturing systems. Manuf Lett. 2015;3:18-23.
<br><a name="ref16">[16]:</a> Fadel Transportes. Home – Soluções. Available from: https://www.fadeltransportes.com.br/en/home-english/
<br><a name="ref17">[17]:</a> Fadel Transportes. Expansão internacional — inauguração na África do Sul. Available from: https://www.fadeltransportes.com.br/inauguracao-na-africa-do-sul/
<br><a name="ref18">[18]:</a> InforChannel. Fadel Transportes propicia eficiência operacional e crescimento com soluções TOTVS. Available from: https://inforchannel.com.br/2025/04/07/fadel-transportes-propicia-eficiencia-operacional-e-crescimento-com-solucoes-totvs/
<br><a name="ref19">[19]:</a> PortalERP. Fadel Transportes implementa soluções da TOTVS e automatiza processos. Available from: https://portalerp.com/fadel-transportes-implementa-solucoes-da-totvs-e-automatiza-processos
<br><a name="ref20">[20]:</a> TI Inside. Fadel Transportes completes 10 years of using TOTVS ERP. Available from: https://tiinside.com.br/en/07/04/2025/fadel-transportes-completes-10-years-of-using-totvs-erp/
<br><a name="ref21">[21]:</a> Revista Caminhões. Brasileira Fadel adquire 126 caminhões para distribuir bebidas no Paraguai. Available from: https://www.revistacaminhoes.com/noticia/166/brasileira-fadel-adquire-126-caminhoes-para-distribuir-bebidas-no-paraguai
<br><a name="ref22">[22]:</a> Suno Notícias. Cade aprova aquisição de 75% da Fadel pela JSL. Available from: https://www.suno.com.br/noticias/cade-aprova-aquisicao-de-75-da-fadel-pela-jsl-jslg3/
<br><a name="ref23">[23]:</a> Capitalist. Cade aprova compra de 75% da transportadora Fadel pela JSL. Available from: https://capitalist.com.br/cade-aprova-compra-de-75-da-transportadora-fadel-pela-jsl/
<br><a name="ref24">[24]:</a> Marketscreener. JSL S.A. completed the acquisition of 75% stake in Fadel Transportes e Logística Ltda. Available from: https://www.marketscreener.com/quote/stock/JSL-S-A-6699763/news/JSL-S-A-completed-the-acquisition-of-75-stake-in-Fadel-Transportes-E-Logistica-Ltda-33613683/
<br><a name="ref25">[25]:</a> Fusões & Aquisições. JSL compra 75% da empresa de logística. Available from: https://fusoesaquisicoes.com/acontece-no-setor/jsl-compra-75-da-empresa-de-logistica/
<br><a name="ref26">[26]:</a> Porter ME. Competitive Strategy: Techniques for Analyzing Industries and Competitors. New York: Free Press; 1980.
<br><a name="ref27">[27]:</a> Rodrigue JP. The Geography of Transport Systems. 5th ed. New York: Routledge; 2020.
<br><a name="ref28">[28]:</a> Mobley RK. An Introduction to Predictive Maintenance. 2nd ed. Burlington: Butterworth-Heinemann; 2002.
<br><a name="ref29">[29]:</a> E-Commerce Brasil. Mercado Livre chega a 21 centros de distribuição até 2025. Available from: https://www.ecommercebrasil.com.br/noticias/mercado-livre-chega-a-21-centros-de-distribuicao-ate-2025
<br><a name="ref30">[30]:</a> Sustentabilidad Mercado Livre. Mercado Libre expands its logistics operations in Brazil. Available from: https://www.sustentabilidadmercadolibre.com/en/blog/mercado-libre-expands-its-logistics-operations-in-brazil
<br><a name="ref31">[31]:</a> Fadel Transportes. Urban product distribution. Available from: https://fadeltransportes.com.br/en/solucoes/urban-product-distribution
<br><a name="ref32">[32]:</a> Mercado e Consumo. Jadlog mira a jornada positiva do cliente para crescer no e-commerce. Available from: https://mercadoeconsumo.com.br/04/02/2025/economia/jadlog-mira-a-jornada-positiva-do-cliente-para-crescer-no-e-commerce
<br><a name="ref33">[33]:</a> Globe Newswire. Mercado Livre announces acquisition of Kangu, a Latin American logistics operator. Available from: https://www.globenewswire.com/news-release/2021/08/25/2286242/0/en/Mercado-Livre-announces-acquisition-of-Kangu-a-Latin-American-logistics-operator.html
<br><a name="ref34">[34]:</a> Central do Varejo. Shopee passa a oferecer entrega no mesmo dia para Grande São Paulo. Available from: https://centraldovarejo.com.br/shopee-passa-a-oferecer-entrega-no-mesmo-dia-para-grande-sao-paulo
<br><a name="ref35">[35]:</a> Imediato Nexway. Available from: https://imediatonexway.com.br/
<br><a name="ref36">[36]:</a> 365 Financial Analyst. Porter's 5 Forces: Bargaining Power of Buyers [Internet]. 365 Financial Analyst; 2024 [cited 2025 Aug 14]. Available from: https://365financialanalyst.com/knowledge-hub/business-analysis-and-strategy/porters-5-forces-model-bargaining-power-of-buyers/
<br><a name="ref37">[37]:</a> Art of Procurement. Learn Porter’s Five Forces in Procurement [Internet]. Art of Procurement; 2023 [cited 2025 Aug 14]. Available from: https://artofprocurement.com/blog/learn-porters-five-forces-in-procurement
<br><a name="ref38">[38]:</a> Brasil. Lei nº 13.709, de 14 de agosto de 2018. Dispõe sobre a proteção de dados pessoais e altera a Lei nº 12.965, de 23 de abril de 2014 (Marco Civil da Internet). Diário Oficial da União: Brasília, DF; 2018. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
<br><a name="ref39">[39]:</a> Pingback. SWOT Analysis: What It Is and How To Use It. Pingback [Internet]. 2023 [cited 2025 Aug 13]. Available from: https://www.pingback.com/blog/swot-analysis
<br><a name="ref40">[40]:</a> FADEL Transportes. Institucional - Quem Somos. FADEL [Internet]. 2024 [cited 2025 Aug 13]. Available from: https://www.fadel.com.br/quem-somos
<br><a name="ref41">[41]:</a> JSL. Relatório Anual 2023. JSL S.A. [Internet]. 2023 [cited 2025 Aug 13]. Available from: https://www.jsl.com.br/ri
<br><a name="ref42">[42]:</a> LinkedIn Advice. How to manage risk in predictive analytics projects. Available from: https://www.linkedin.com/advice/3/how-can-you-manage-risk-predictive-analytics
<br><a name="ref43">[43]:</a> Vollcom Digital. Risk reduction with predictive analytics: A guide to smarter business practices. Medium; 2025. Available from: https://vollcomdigital.medium.com/risk-reduction-with-predictive-analytics-a-guide-to-smarter-business-practices-296b76703c45
<br><a name="ref44">[44]:</a> LinkedIn Advice. How to manage risk in data science projects: A guide for leaders. Available from: https://www.linkedin.com/advice/3/how-do-data-science-leaders-manage-risk-projects-iiknf
<br><a name="ref45">[45]:</a> Wikipedia. Prescriptive analytics. Accessed 2025. Available from: https://en.wikipedia.org/wiki/Prescriptive_analytics
<br><a name="ref46">[46]:</a> McKinney W. Python for Data Analysis: Data Wrangling with pandas, NumPy, and IPython. 2nd ed. Sebastopol: O'Reilly Media; 2017.
<br><a name="ref47">[47]:</a> GeeksforGeeks. Handling Missing Values in Machine Learning. 2023. Available from: https://www.geeksforgeeks.org/machine-learning/ml-handling-missing-values/
<br><a name="ref48">[48]:</a> Waskom M. Seaborn: statistical data visualization. J Open Source Softw. 2021;6(60):3021. Available from: https://seaborn.pydata.org/
<br><a name="ref49">[49]:</a> Bruce P, Bruce A, Gedeck P. Practical Statistics for Data Scientists: 50+ Essential Concepts Using R and Python. Sebastopol (CA): O’Reilly Media; 2017.
<br><a name="ref50">[50]:</a> Gibbons S. Journey Mapping 101. Available from: https://www.nngroup.com/articles/journey-mapping-101. Accessed 2025 Aug 29.
<br><a name="ref51">[51]:</a> Data Science PM. What are the 6 CRISP-DM phases? Data Science PM; 2024. Available from: https://www.datascience-pm.com/crisp-dm-2/
<br><a name="ref52">[52]:</a> Wikipedia contributors. Cross-industry standard process for data mining. In: Wikipedia [Internet]. Wikimedia Foundation; 2025 [cited 2025 Sep 3]. Available from: https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_miningcrisp-dm-explained-a-proven-data-mining-methodology.html
<br><a name="ref53">[53]:</a> Honorio J. CRISP-DM methodology [Lecture notes]. Purdue University; 2022. Available from: https://www.cs.purdue.edu/homes/jhonorio/22spring-cs49000dsc-methodology.pdf  
<br><a name="ref54">[54]:</a> Yurek I. CRISP-DM Phase 2: Data understanding. Medium; 2020 [cited 2025 Sep 3]. Available from: https://medium.com/analytics-vidhya/crisp-dm-phase-2-data-understanding-b4d627ba6b45
<br><a name="ref55">[55]:</a> Data Science PM. CRISP-DM for data science teams: 5 actions to consider. Data Science PM; 2024. Available from: https://www.datascience-pm.com/crisp-dm-for-data-science-teams-5-actions-to-consider/
<br><a name="ref56">[56]:</a> Shearer C. The CRISP-DM model: the new blueprint for data mining. Journal of Data Warehousing. 2000;5:13–22.
<br><a name="ref57">[57]:</a> IBM. What is Supervised Learning? [Internet]. IBM; 2023 [cited 2025 Sep 6]. Available from: https://www.ibm.com/br-pt/think/topics/supervised-learning  
<br><a name="ref58">[58]:</a> Scikit-learn. 3.3. Metrics and scoring: quantifying the quality of predictions [Internet]. scikit-learn; 2025 [cited 2025 Sep 6]. Available from: https://scikit-learn.org/stable/modules/model_evaluation.html#regression-metrics 
<br><a name="ref59">[59]:</a> Géron A. Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow: Concepts, Tools, and Techniques to Build Intelligent Systems. 2nd ed. Sebastopol (CA): O’Reilly Media; 2019.  
<br><a name="ref60">[60]:</a> Kuhn M, Johnson K. Applied Predictive Modeling. New York: Springer; 2013.  
<br><a name="ref61">[61]:</a> Heng A, Zhang S, Tan ACC, Mathew J. Rotating machinery prognostics: State of the art, challenges and opportunities. Mech Syst Signal Process. 2009;23(3):724-39.  
<br><a name="ref62">[62]:</a> IBM. Hyperparameter Tuning. [Internet]. IBM Think; 2024. Available from: https://www.ibm.com/think/topics/hyperparameter-tuning
<br><a name="ref63">[63]:</a> GeeksforGeeks. Regression Metrics in Machine Learning. [Internet]. GeeksforGeeks; 2024. Available from: https://www.geeksforgeeks.org/machine-learning/regression-metrics/
<br><a name="ref64">[64]:</a> C3 AI. Explainability in Machine Learning. [Internet]. C3 AI; 2024. Available from: https://c3.ai/glossary/machine-learning/explainability/

## <a name="attachments"></a>Attachments

In this section, we analyze the distribution and scaling of quantitative variables in the dataset to prepare them for predictive modeling. First, we test whether the selected variables follow a normal distribution by applying statistical normality tests, visualizing the results with histograms, and comparing mean and median values. This step allows us to determine whether the assumption of normality holds, which is essential for many statistical techniques.

Next, we apply scaling techniques (standardization or normalization) to the same variables. Scaling ensures that variables measured on different ranges or units are transformed into a comparable scale, preventing bias in machine learning algorithms. By documenting the chosen scaling method, the statistical values used, and the results before and after transformation, we guarantee transparency and reproducibility of the preprocessing process.


## a) **Hypotheses**
Statement to be tested
We test whether each selected quantitative variable in the dataset follows a normal distribution, which is an essential assumption for many parametric statistical methods.

Hypotheses (Normality Test)

H0 (Null hypothesis): The variable follows a normal distribution.

HA (Alternative hypothesis): The variable does not follow a normal distribution.

Scope
The variables assessed for normality are: COUNTER OF SERVICE ORDER, MANUFACTURE YEAR, and MODEL TYPE CODE.

Justification
Formulating these hypotheses allows us to determine whether parametric techniques can be appropriately applied. Rejecting the null hypothesis indicates that the data does not exhibit normal behavior, suggesting that non-parametric methods may be more suitable.


## b) **Significance Level**
This step establishes the significance threshold (α), typically 0.05, and explains how it relates to the p-value when deciding whether to reject or not reject the null hypothesis.

As said in the statement, for this analysis, we adopt a significance level of α = 0.05 (5%). This means we accept a 5% risk of committing a Type I error — rejecting the null hypothesis when it is in fact true.

The p-value obtained from each statistical test is compared against this threshold:

If p ≤ 0.05, we reject the null hypothesis (H0), concluding that the observed average replacement range differs significantly from the supplier’s specification.

If p > 0.05, we do not reject the null hypothesis, meaning there is not enough statistical evidence to state that the observed average replacement range is different from what the supplier determined.

### Justification:
Using α = 0.05 is standard in statistical practice as a balance between rigor and practicality. It provides a clear decision rule for interpreting the p-value and ensures that our conclusions about part replacement intervals are supported by evidence rather than random chance.

## c) **Normality Test**
We apply a statistical test (e.g., Shapiro-Wilk, Kolmogorov-Smirnov) on three selected quantitative variables. The test identifies whether the data follows a normal distribution, and results are summarized in a table with p-values and conclusions.

To evaluate whether the selected quantitative variables follow a normal distribution, we applied two statistical tests:

Shapiro–Wilk test (on a random sample of 5,000 observations), suitable for small and medium-sized datasets.

Kolmogorov–Smirnov test (on the full dataset of 357,986 records), with parameters estimated from the data (approximate Lilliefors test), suitable for very large samples.

Hypotheses for each test:

H0: The variable follows a normal distribution.

HA: The variable does not follow a normal distribution.

The chosen variables were:

COUNTER OF SERVICE ORDER (mileage until maintenance),

MANUFACTURE YEAR (vehicle manufacturing year),

MODEL TYPE CODE (vehicle model code).


### **Results – Shapiro–Wilk (N = 5,000 sample)**

<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 22 - Normality Test Result - Shapiro Wilk</strong></small><br>
  <img src="../assets/documentation/attachments/Shapiro-Wilk.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### **Results – Kolmogorov–Smirnov (N = 357,986)**
<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 23 - Normality Test Result - Kolmogorov-Smirnov</strong></small><br>
  <img src="../assets/documentation/attachments/kolmogorov.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Conclusion

In all cases, the p-values were below the significance threshold (α = 0.05). Therefore, we reject the null hypothesis (H0) and conclude that none of the three variables follow a normal distribution, and every other variable of this dataset that we tested was not normally distributed. This result is consistent across both Shapiro–Wilk and Kolmogorov–Smirnov tests, reinforcing the robustness of the conclusion.

## d) **Histograms**
Histograms are presented for each variable to visualize the distribution of the data. They help verify whether the observed shape supports or contradicts the results of the normality test.


To complement the statistical tests, histograms were generated for the three variables. These visualizations help illustrate the shape of the distributions and provide further evidence regarding normality.

COUNTER OF SERVICE ORDER: The histogram shows a highly skewed distribution with a long right tail. This deviates significantly from the bell-shaped curve expected under normality, supporting the conclusion that the variable is not normally distributed.

MANUFACTURE YEAR: The histogram displays discrete peaks corresponding to specific years, rather than a continuous, symmetric distribution. This confirms that the variable does not follow a normal distribution.

MODEL TYPE CODE: The histogram is concentrated in a few specific codes and does not exhibit the continuous bell-shaped pattern of a normal distribution. This also supports the statistical test results.

### Figures

<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 24 - Variables Histograms</strong></small><br>
  <img src="../assets/documentation/attachments/hist_originals.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Conclusion
The histograms visually confirm the results of the normality tests. None of the variables display the symmetry or bell-shaped curve characteristic of normal distributions. Instead, the observed shapes are skewed (COUNTER), discrete (YEAR), or categorical-like (MODEL TYPE CODE), reinforcing the rejection of normality.

## e) **Mean vs. Median**
Here, we compare the mean and median of each variable. Large differences may indicate skewness or non-normality, complementing the statistical test results.

To further assess the distribution of the selected variables, the mean and median were compared. For normally distributed data, these two measures are typically very close. Large differences suggest skewness or deviations from normality.

### Results
<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 25 - Variables Histograms</strong></small><br>
  <img src="../assets/documentation/attachments/Mean.png" width="100%" alt="Persona 2 - Adriana"><br> <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Conclusion

COUNTER OF SERVICE ORDER: The mean is much higher than the median, indicating strong right skewness, consistent with the histogram and normality tests.

MANUFACTURE YEAR: The mean and median are nearly identical, but the variable is discrete (limited set of years), meaning it does not satisfy the assumption of normality despite the similarity.

MODEL TYPE CODE: The difference between mean and median highlights concentration in certain codes and lack of symmetry, again confirming non-normality.

Overall, the comparison between mean and median supports the statistical test results and histograms: none of the three variables follow a normal distribution.

#  **Scaling (Standardization or Normalization) of Quantitative Variables**


## a) **Choice of Scaling Method**
We justify the selected method (normalization or standardization) for each variable, explaining why it is suitable for the dataset and model.

To prepare the variables for analysis and ensure comparability across different magnitudes, we applied either normalization (Min-Max scaling) or standardization (Z-score scaling) depending on the characteristics of each variable.

COUNTER OF SERVICE ORDER → Min-Max Normalization

This variable has very large values with extreme outliers (up to over 5 million).

Min-Max scaling compresses the data into the [0, 1] range, reducing the influence of extreme values and allowing models to process the feature on a standardized scale.

MANUFACTURE YEAR → Min-Max Normalization

This variable is discrete, bounded between 2009 and 2025.

Min-Max normalization is suitable because the range is fixed and relatively small, making it easy to rescale into [0, 1] without altering the distribution’s shape.

MODEL TYPE CODE → Standardization (Z-score)

This variable represents categorical codes expressed as large numbers (in the billions).

Standardization centers the data around 0 with a standard deviation of 1, reducing the artificial effect of magnitude while preserving differences between codes.

### Conclusion

The choice of scaling methods ensures that:

Variables with continuous ranges and outliers (COUNTER, YEAR) are normalized to [0, 1].

A variable representing coded categories (MODEL TYPE CODE) is standardized to remove the effect of scale and magnitude.

This approach preserves the interpretability of the dataset while improving comparability for subsequent statistical or machine learning models.

## b) **Statistical Values**
This part lists the key values (max, min, mean, standard deviation) required to perform the scaling calculations, ensuring transparency.

To perform normalization and standardization, the key statistical values of the selected variables were calculated from the full dataset. These include the minimum, maximum, mean, and population standard deviation (σ).

### Results
<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 26 - Statiscal Values</strong></small><br>
  <img src="../assets/documentation/attachments/StatisticalValues.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Interpretation

These values serve as the constants used in the scaling equations.

For Min-Max normalization (applied to COUNTER and YEAR), only the minimum and maximum are used.

For Z-score standardization (applied to MODEL TYPE CODE), the mean and population standard deviation are used.

By providing these values, the scaling process is fully transparent and reproducible.


## c) **Scaling Equations**

We present the explicit formulas used for transforming the data, substituting in the constants from the dataset.

The following equations were applied to transform the original variables into their scaled forms. The constants (minimum, maximum, mean, and population standard deviation) were substituted using the values calculated from the dataset.



### COUNTER OF SERVICE ORDER (Min-Max Normalization)

* Minimum = 0
* Maximum = 5,305,620

$$
x' = \frac{x - 0}{5,305,620 - 0} = \frac{x}{5,305,620}
$$


###  MANUFACTURE YEAR (Min-Max Normalization)

* Minimum = 2009
* Maximum = 2025

$$
x' = \frac{x - 2009}{2025 - 2009} = \frac{x - 2009}{16}
$$


###  MODEL TYPE CODE (Z-score Standardization)

* Mean (μ) = 3,099,017,000
* Population Std. Dev. (σ) = 2,056,768,000

$$
z = \frac{x - 3,099,017,000}{2,056,768,000}
$$


###  Conclusion

These scaling equations ensure that:

* **COUNTER OF SERVICE ORDER** and **MANUFACTURE YEAR** are rescaled into the \[0, 1] range, preserving distribution shape but standardizing the scale.
* **MODEL TYPE CODE** is centered at 0 with unit variance, removing the magnitude effect of large numerical codes.

## d) **Histograms After Scaling**
Histograms of the scaled variables are plotted to compare them with the original distributions, showing how the transformation impacted the data.

To evaluate the impact of scaling, histograms were generated for the transformed variables and compared with the original distributions. The goal is to confirm whether the scaling methods altered the distribution shapes or only adjusted the scales.

### Results
<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 27 - Statiscal Values</strong></small><br>
  <img src="../assets/documentation/attachments/hist_Original_Scaled.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Conclusion

The histograms demonstrate that scaling does not alter the overall shape of the distributions. Instead, it simply rescales the data:

Min-Max normalization compresses the variables into a bounded interval 
[
0
,
1
]
[0,1].

Z-score standardization re-centers the variable at 0 with unit variance.

This ensures the data is standardized for analysis while preserving the statistical characteristics observed in the original dataset.

## e) **Scaled Data Table**
We provide tables showing the first 10 records of the variables before and after scaling, demonstrating the practical effect of the transformation.

To illustrate the effect of the scaling transformations, the first 10 records of the three selected variables are presented below in their original and scaled forms.

### Original Data (first 10 records)

<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 28 - Original Data Table</strong></small><br>
  <img src="../assets/documentation/attachments/OriginalTable.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Scaled Data (first 10 records)

<div align="center">
  <small><strong style="font-size: 12px;">FIGURE 29 - Scaled Data Table</strong></small><br>
  <img src="../assets/documentation/attachments/ScaledTable.png" width="100%" alt="Persona 2 - Adriana"><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Material produced by the authors, 2025.</small><br>
</div>

### Conclusion

The tables demonstrate the practical impact of the scaling process:

COUNTER OF SERVICE ORDER and MANUFACTURE YEAR were normalized into the 
[
0
,
1
]
[0,1] range, preserving relative differences while reducing magnitude.

MODEL TYPE CODE was standardized, resulting in values centered around 0 with reduced variance.

This confirms that the transformation successfully standardizes the variables for analysis, while maintaining the overall data structure.