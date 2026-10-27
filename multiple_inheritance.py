class male_parent:
    def father(self):
        print(" i am father")
class female_parent:
    def father(self):
        print(" i am mother")
class child(female_parent,male_parent):
    pass
c=child()
c.father()
c.father()

