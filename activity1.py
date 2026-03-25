class Stringreverse():
    def reverse(self,text):
        rev=""
        for i in text:
            rev=i+rev
        return rev
text=input("Enter text:")
r1=Stringreverse()
print(f"The reversed text is {r1.reverse(text)}")















