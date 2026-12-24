import csv, random, json
from datetime import date, timedelta
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
random.seed(11)
root=Path(__file__).parent
products=[('Electronics','Laptop',65000),('Electronics','Phone',28000),('Fashion','Shoes',3500),('Home','Mixer',5200),('Grocery','Rice 10kg',850)]
cities=['Hyderabad','Bengaluru','Chennai','Pune','Mumbai']
rows=[]
for i in range(1500):
    cat,prod,price=random.choice(products)
    d=date(2026,1,1)+timedelta(days=random.randrange(330))
    qty=random.choices([1,2,3],[.7,.22,.08])[0]
    discount=random.choice([0,0,5,10,15])
    gross=price*qty; net=round(gross*(1-discount/100),2)
    rows.append([f"ORD{i+1:05d}",d.isoformat(),random.choice(cities),cat,prod,qty,price,discount,net,random.choice(['Online','Store','App'])])
with open(root/'data'/'raw_sales_sample.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['Order ID','Order Date','City','Category','Product','Quantity','Unit Price','Discount %','Net Amount','Channel']); w.writerows(rows)

fig,ax=plt.subplots(figsize=(13,4.2)); ax.axis('off')
boxes=[('CSV / API\nSources','#DBEAFE'),('Azure Data Factory\nIngest + Schedule','#BFDBFE'),('ADLS Gen2\nBronze / Silver','#FEF3C7'),('Azure SQL Database\nGold Tables','#D1FAE5'),('Power BI\nDashboard','#FCE7F3')]
for i,(label,color) in enumerate(boxes):
    x=.02+i*.195
    ax.add_patch(FancyBboxPatch((x,.32),.16,.36,boxstyle='round,pad=.015',facecolor=color,edgecolor='#1F3864',linewidth=1.6,transform=ax.transAxes))
    ax.text(x+.08,.5,label,ha='center',va='center',fontsize=11,fontweight='bold',transform=ax.transAxes)
    if i<4:
        ax.add_patch(FancyArrowPatch((x+.165,.5),(x+.19,.5),arrowstyle='->',mutation_scale=18,color='#1F3864',transform=ax.transAxes))
ax.set_title('Azure Data Pipeline Architecture',fontsize=16,fontweight='bold',color='#1F3864')
plt.tight_layout(); plt.savefig(root/'images'/'architecture.png',dpi=180); plt.close()
print(len(rows), round(sum(r[8] for r in rows),2))
