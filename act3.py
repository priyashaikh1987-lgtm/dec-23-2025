class India():
    def capital(self):
        print("New Delhi is the capital of India")
    def language(self):
        print("hindi is the most widly spoken language in India")
    def location(self):
        print("the cordinates of India are 8°4' N to 37°6' N and 68°7' E to 97°25' E")
class Canada():
    def capital(self):
        print("the capital of canada is ottawa")
    def language(self):
        print("the offical languages of canada are english and french")
    def location(self):
        print("the cordinates of canada are 56.1304° N, 106.3468° W")
i1 = India()
c1 = Canada()
for country in (i1,c1):
    country.capital()
    country.language()
    country.location()