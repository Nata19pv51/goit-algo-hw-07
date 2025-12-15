class Comment:
    DELETED_MESSAGE = "Цей коментар було видалено."
    
    def __init__(self, text, author):
        self.text = text
        self.author = author
        self.replies = []
        self.is_deleted = False
        
    def add_reply(self, reply):
        if not self.is_deleted:
            self.replies.append(reply)
        else:
            print(f"Помилка: Неможливо додати відповідь до видаленого коментаря.")
    
    def remove_reply(self):
        if not self.is_deleted:
            self.text = self.DELETED_MESSAGE
            self.is_deleted = True
        else:
            print("Цей коментар видалений раніше.")
        
    def display(self, depth = 0):
        indent = "  " * depth
        
        if self.is_deleted:
            show_text = f"[{self.DELETED_MESSAGE}]"
        else:
            show_text = self.text
            
        print(f"{indent} {self.author}: {show_text}")
        
        for reply in self.replies:
            reply.display(depth + 1)

if __name__ == "__main__":
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)

    reply1.remove_reply()

    root_comment.display()