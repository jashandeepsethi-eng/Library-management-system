class RecommendationEngine:
    
    def __init__(self, library_instance):
        self.library = library_instance

    def recommend_books(self, student_id, borrow_history_instance, top_n=3):
        
        
        target_member = None
        for member in self.library.members:
            if member.student_id == student_id:
                target_member = member
                break
        
        if not target_member:
            print(f"[Error] Member ID '{student_id}' does not exist.")
            return []
        read_titles = borrow_history_instance.history if hasattr(borrow_history_instance, 'history') else set()
        
    
        favorite_categories = {}
        favorite_authors = {}
        
        for book in self.library.books:
            if book.title in read_titles:
                favorite_categories[book.category] = favorite_categories.get(book.category, 0) + 1
                favorite_authors[book.author] = favorite_authors.get(book.author, 0) + 1

        recommendations = []

        
        for book in self.library.books:
            if book.title in read_titles:
                continue 
            
            
            score = 0.0
            if book.category in favorite_categories:
                score += favorite_categories[book.category] * 2.0  
            if book.author in favorite_authors:
                score += favorite_authors[book.author] * 1.5      
            
            score += book.rating * 0.5                             
            
            recommendations.append((book, score))

    
        recommendations.sort(key=lambda item: item[1], reverse=True)
        
        print(f"\nPersonalized Recommendations for {target_member.name}")
        display_list = recommendations[0:top_n]
        if not display_list:
            print("No matching recommendations found. Try exploring new categories!")
        for idx, (book, score) in enumerate(display_list, 1):
            print(f"{idx}. '{book.title}' by {book.author} [{book.category}] - Rating: {book.rating} (Match Score: {score:.2f})")
            
        return [item[0] for item in display_list]