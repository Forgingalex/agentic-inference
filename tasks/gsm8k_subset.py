"""Small subset of reasoning problems for fast experimentation."""


class GSM8KSubset:
    """Tiny subset of GSM8K-style math problems."""
    
    def __init__(self):
        """Initialize with a small set of problems."""
        self.problems = [
            {
                "question": "Janet has 3 apples. She buys 5 more apples. How many apples does she have now?",
                "answer": "8"
            },
            {
                "question": "A store has 12 books. They sell 4 books. How many books are left?",
                "answer": "8"
            },
            {
                "question": "Tom has 15 marbles. He gives away 6 marbles to his friend. How many marbles does Tom have left?",
                "answer": "9"
            },
            {
                "question": "Sarah has 20 stickers. She uses 7 stickers. How many stickers does she have remaining?",
                "answer": "13"
            },
            {
                "question": "A box contains 18 cookies. If 9 cookies are eaten, how many cookies remain?",
                "answer": "9"
            },
            {
                "question": "Mike has 25 toy cars. He buys 10 more toy cars. How many toy cars does Mike have in total?",
                "answer": "35"
            },
            {
                "question": "There are 30 students in a class. 12 students are absent. How many students are present?",
                "answer": "18"
            },
            {
                "question": "A bakery makes 24 muffins. They sell 15 muffins. How many muffins are left?",
                "answer": "9"
            },
            {
                "question": "Lisa has 14 pencils. She loses 5 pencils. How many pencils does Lisa have now?",
                "answer": "9"
            },
            {
                "question": "A farmer has 22 chickens. He sells 8 chickens. How many chickens does the farmer have left?",
                "answer": "14"
            }
        ]
    
    def __len__(self):
        """Return the number of problems."""
        return len(self.problems)
    
    def __getitem__(self, idx):
        """Get a problem by index.
        
        Args:
            idx: Index of the problem
            
        Returns:
            Dictionary with 'question' and 'answer' keys
        """
        return self.problems[idx]
    
    def get_all(self):
        """Get all problems.
        
        Returns:
            List of problem dictionaries
        """
        return self.problems

