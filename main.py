entry = "Whisk 250g flour,2tsp baking powder,½tsp soda,1T sugar,½tsp salt; fold 300ml buttermilk,2 yolks,40g brown butter lumpy; rest 10m, fold 2 stiff whites; 80ml,190°C, flip at bubbles,60s—never press."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
