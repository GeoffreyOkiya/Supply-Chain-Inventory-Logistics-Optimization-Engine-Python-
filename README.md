# Supply-Chain-Inventory-Logistics-Optimization-Engine-Python-
An advanced supply  chain optimization engine built in python using pandas, Numpy and NetworkX  to simulate retail demand spikes ,model EOQ/ROP inventory frameworks and optimize distribution network logistics via graph theory.


SUPPLY CHAIN INVENTORY & LOGISTICS OPTIMIZATION ENGINE (PYTHON)

##Mathematical &Analytical Frameworks
This project bypasses surface_level visual tracking to implement active operational research models directly in code:\
     #####   1.Economic Order Quantity (EOQ)
    Balances corporate holding costs against administrative setup fees to calculate the absolute lowest_cost batch size to order from suppliers.      $$EOQ = \sqrt{\frac{2DS}{H}}}$$

    #####  2 Safety Stock & Reorder Point (ROP)  with Statiscal Variance
    Accounting for supplier delievery lead_time volatility , the engine calculates a dynamic buffer (Safety Stock) using a 95% service factor ,set a hard trigger threshold ROP to protect the business against unexpected out of stock scenarios.

    ##### 3 . Logistics Route  Optimization ( Graph Theory)
    Model a complex multi_node   distribution network using 'networkx' .It calculates the absolute shortest  path and lowest shipping cost from  primary hubs to regional distribution centers.


    #### Tech Stack & Architecture
    **Language - Python
    **Data Core - Pandas ,Numpy{Data Structures, array operations ,variance analytics}
    ** Network Graph Optimization  - Networkx (Shortest path/ dijkistra's algorithim weight scaling)
    ** Data Visualization  - Plotly Express & Plotly Graph objects (interasctive , browser-based graphing)


    SAMPLE ENGINE DATA OUTPUT ANalysis 
      
        INVENTORY OPTIMIZATION RESULTS   
        SKU  Annual_Demand  Optimal_Order_Quantity_EOQ  Safety_Stock  Reorder_Point_ROP
0  PROD_001          29077                         984           279                810
1  PROD_002          16160                         868           155                445
2  PROD_003          17572                        1623           156                475
3  PROD_004          38715                        1759           359               1048
4  PROD_005          31159                        1578           275                828
from the code it will generate raw data from the start            
