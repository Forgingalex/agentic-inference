"""
Dataset: GSM8K-Lite (Curated subset)
Focus: Multi-step arithmetic and logical reasoning.
"""

class GSM8KSubset:
    """
    A curated collection of Grade School Math word problems 
    designed to test multi-step reasoning capabilities.
    """
    
    def __init__(self):
        # prevent shell expansion issues and 
        # ensure the parser focuses on the numeric values.
        self.problems = [
            {
                "question": "A clothing store is offering a 20% discount on all items. If a jacket costs 120, and there is a 5% sales tax applied after the discount, what is the final price?",
                "answer": "100.8",
                "difficulty": "medium"
            },
            {
                "question": "A water tank is 2/5 full. After adding 60 liters of water, it becomes 3/4 full. What is the total capacity of the tank in liters?",
                "answer": "171.43", 
                "difficulty": "hard"
            },
            {
                "question": "James buys 3 packs of cards for 15 each. He then sells two-thirds of the cards for a total of 40. If he sells the remaining cards for 5 each, what is his total profit?",
                "answer": "70", 
                "difficulty": "medium"
            },
            {
                "question": "A bakery makes 60 cookies. They sell 1/2 of them in the morning and 1/3 of the remaining cookies in the afternoon. How many cookies are left?",
                "answer": "20",
                "difficulty": "medium"
            },
            {
                "question": "A car travels at 60 mph for 2 hours and then at 45 mph for 3 hours. What is the average speed of the car for the entire journey in mph?",
                "answer": "51",
                "difficulty": "hard"
            },
            {
                "question": "If 5 machines can produce 5 widgets in 5 minutes, how many minutes does it take 100 machines to produce 100 widgets?",
                "answer": "5",
                "difficulty": "medium"
            },
            {
                "question": "A farmer has chickens and rabbits. There are 35 heads and 94 feet in total. How many chickens does the farmer have?",
                "answer": "23",
                "difficulty": "hard"
            },
            {
                "question": "A book has 300 pages. If Sarah reads 20 pages a day, but every 5th day she reads 40 pages, how many days will it take her to finish the book?",
                "answer": "13",
                "difficulty": "hard"
            }
        ]
    
    def __len__(self):
        return len(self.problems)
    
    def get_all(self):
        return self.problems