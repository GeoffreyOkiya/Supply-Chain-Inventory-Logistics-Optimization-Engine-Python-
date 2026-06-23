import pandas as pd
import numpy as np
import networkx as nx
import plotly.express as px 
import plotly.graph_objects as go 

print("generating supply chain dataset")
np.random.seed(42)
days=365
products= {
    'SKU':[f'PROD_{i:03d}'for i in range(1,6)],
    'Category':['Electronics','Electronics','Apparel','Apparel','Home Goods'],
    'Unit_Cost':[250.00,120.00,15.00, 45.00,85.00],
    'Holding_Cost_Annual':[30.00,15.00,2.00,5.00,10.00],
    'Order_Setup_Cost':[500.00,350.00,150.00,200.00,400.00]
}
df_products = pd.DataFrame(products)
order_records=[]
for idx,row in df_products.iterrows():
    base_demand=np.random.randint(20,100)
    for day in range(1,days+1):
        seasonality = 1.5 if 270 <=day <=360 else 1.0
        daily_demand = int(np.random.poisson(base_demand) * seasonality)
        lead_time = int(np.random.normal(loc=7,scale=2))
        lead_time = max(2,lead_time)
        order_records.append({
            'Day':day,
            'SKU':row['SKU'],
            'Units_Demanded':daily_demand,
            'Supplier_Lead_Time_Days':lead_time
        })
        
        df_demand = pd.DataFrame(order_records)
        print("optimizing warehouse inventory levels")
        df_annual_demand =df_demand.groupby('SKU')['Units_Demanded'].sum().reset_index()
        df_annual_demand.rename(columns={'Units_Demanded':'Annual_Demand'},inplace=True)
        
    
        
        
        df_metrics =  df_demand.groupby('SKU').agg(
            
            Avg_Daily_Demand=('Units_Demanded','mean'),
            
             Avg_Lead_Time=('Supplier_Lead_Time_Days', 'mean'),
             Std_Lead_Time=('Supplier_Lead_Time_Days','std')
         
        ).reset_index()
        
        df_analysis = df_products.merge(df_annual_demand,  on='SKU').merge(df_metrics, on='SKU')
        df_analysis['Optimal_Order_Quantity_EOQ'] = np.sqrt(
            (2* df_analysis[ 'Annual_Demand'] * df_analysis['Order_Setup_Cost']) / df_analysis['Holding_Cost_Annual']
            
        ).astype(int)
        
        
        
        #assuming  a 95% service level factor of 1.65 from the Z Score multplier  i calculate safety stock and reorder points
        df_analysis['Safety_Stock'] = (1.645 * df_analysis['Std_Lead_Time'] * df_analysis['Avg_Daily_Demand']).fillna(0).astype(int)
        df_analysis['Reorder_Point_ROP'] =((df_analysis['Avg_Daily_Demand'] * df_analysis['Avg_Lead_Time']) + df_analysis['Safety_Stock']).fillna(0).astype(int)
        print("\n  INVENTORY OPTIMIZATION RESULTS   ")
        print(df_analysis[['SKU','Annual_Demand','Optimal_Order_Quantity_EOQ', 'Safety_Stock','Reorder_Point_ROP']])
        print("\n Finding Optimized Shipping Pathways..")
        
        G= nx.Graph()
        edges = [
        
        
     
     
     
     
 
 
     
                                                         ('Central_Hub','East_Warehouse', 120),
                                                          ('Central_Hub','West_Warehouse', 310),
                                                          ('East_Warehouse','New_York_DC',45),
                                                          ('East_Warehouse','Atlanta_DC',85),
                                                          ('West_Warehouse','LA_DC',60),
                                                          ('West_Warehouse','Seattle_DC',110),
                                                          ('Central_Hub','Atlanta_DC',190)
                                                       ]
        G.add_weighted_edges_from(edges)
                                                      
                                                       
                                                       
optimal_ny_route = nx.shortest_path(G, source='Central_Hub',target='New_York_DC' , weight='weight')
optimal_ny_cost = nx.shortest_path_length(G, source='Central_Hub',target='New_York_DC' ,weight='weight')



print("Does Central_Hub exist in graph?", G.has_node('Central_Hub'))
print("Does LA_DC exist in graph?", G.has_node('LA_DC'))


import networkx as nx
if G.has_node('Central_Hub') and G.has_node('LA_DC'):
    
    undirected_G = G.to_undirected()
    has_path = nx.has_path(undirected_G, 'Central_Hub', 'LA_DC')
    print("Is there an undirected path between them?", has_path)



optimal_la_route = nx.shortest_path(G, source='Central_Hub',target='LA_DC', weight='weight')
optimal_la_cost = nx.shortest_path_length(G, source='Central_Hub',target='LA_DC', weight='weight')
print(f" Best Route to NY :{' -> '.join(optimal_ny_route)}(Cost Score:${optimal_ny_cost})")
print(f" Best Route to LA :{' -> '.join(optimal_la_route)}(Cost Score:${optimal_la_cost})")
print("\n Creating visual interactive report outputs  ")

fig_demand = px.line(
    df_demand,
    x='Day',
    y='Units_Demanded',
    color='SKU',
    title='365-Day Historical Product Demand Timeline (With Q4 Seasonality Spikes)',
    template='plotly_white'
)
fig_demand.show()
fig_inventory = go.Figure(data=[
    go.Bar(name='Optimal Order Quantity (EOQ)', x=df_analysis['SKU'], y=df_analysis['Optimal_Order_Quantity_EOQ'], marker_color='teal'),
    go.Bar(name='Reorder Point (ROP)', x=df_analysis['SKU'], y=df_analysis['Reorder_Point_ROP'], marker_color='coral')
])
fig_inventory.update_layout(
    title='Inventory Strategy Control Matrix per SKU',
    barmode='group',
    template='plotly_white'
)
fig_inventory.show()
print("\n Project code ran successfully Visual assets opened in your browser window.")

print( "\n Saving  Raw data to csv files so you can look at it ..")
df_products.to_csv('1_raw_product_catalog.csv' , index=False)
df_products.to_csv('2_raw_daily_demand.csv' , index=False)
df_analysis.to_csv('3_final_inventory_calculations.csv' , index=False)
print ( "Done  check your folder for 3 new CSV files")

