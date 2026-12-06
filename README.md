# Give-code-face
Efua Mireku Duker
cohort A
mobile money fee calculator
## how to run main.py
enter the transfer amount and network when prompted
live app link:
https://id-preview--e69120d2-440f-4e1d-b547-da6ef2d965a4.lovable.app/?__lovable_receipt=mat_0f5m0tcwf68hevxjsnhkq5a76s
## test table
Test case| input (amount& network)| App output/ result|Match ?|
**high tier(same network)**|GH¢2000|Fee Tier: category 3 (high) <br> Transfer fee: GH¢ 10.00 <br> Total amount: GH¢ 2010|Yes [cite:14]|
**Medium Tier(same network)**.|GH¢ 250| Fee Tier: category 2(medium) Transfer Fee: GH¢ 255.5 |Yes[cite: 15]|
**Medium Tier(off network surcharge)**. |Gh¢ 600,off-network(‘no’)|cross network fee added. <br> Fee Tier: category 2 (medium) <br> Transfer fee : GH¢ 800 <br> Total amount: GH₵ 608.00 | Yes[cite: 16] |
**Boundary/ off-network surcharge**| GH¢ 1,000, off-network (‘no’)|cross network fee added. <br> Fee Tier: category 2 (medium) <br> Transfer Fee: GH₵ 8.00 <br> Total amount: GH₵ 1008.00 | Yes[cite: 17, 18] |
## Reflection
1. **Recognisable parts:** The fee tiers, thresholds, and calculations stayed the same in the web app's backend logic[cite: 2, 4].
2. **Differences:** The app's output matched my Python script because the prompt strictly kept my rules[cite: 4].
3. **AI Additions:** The AI added user-friendly interface boxes and input buttons that I didn't code, which made it look cleaner[cite: 4].
4. **Target Users & Changes:** Everyday mobile money users could use it. Before it. Before launching it publicly, I would add security checks and database storage[cite: 4].
