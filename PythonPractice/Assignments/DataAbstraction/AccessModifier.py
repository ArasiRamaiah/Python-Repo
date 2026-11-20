# Hello!
# Name mangling to access private member
# Private members are not accessible directly outside the class but can be accessed using name mangling.
# Protected members are accessible within the class and its subclasses but should be treated as non-public.
# Public members are accessible from anywhere.  
# In Python, these are just conventions and do not enforce access restrictions like in some other languages.

class Demo:
    def __init__(self):
        __a=90
        self.pub="park"
        self._prote="cake"
        self.__priv="phone"
    def Show(self):
        print(self.pub,self._prote,self.__priv)
d=Demo()
d.Show()
#print(d.__a)#private so cannot print
            #directly

class Test:
    def __init__(self):
        self.__privatev=42

    def get_private(self):
        return self.__privatev
t=Test()
#print(t.__privater) error
print(t.get_private())
                    