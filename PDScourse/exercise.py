import pandas as pd  
orders = pd.DataFrame({ 
    "order_id": [1, 2, 3, 4, 5, 5], 
    "city": ["Phnom Penh", " siem reap", "Phnom Penh", "Battambang", "Siem Reap", "Siem Reap"], 
    "product": ["Coffee", "Tea", "Coffee", "Juice", "Tea", "Tea"], 
    "qty":   [2, 1, None, 3, 4, 4], 
    "price": ["1.50", "1.20", "1.50", "2.00", "1.20", "1.20"], 
}) 
