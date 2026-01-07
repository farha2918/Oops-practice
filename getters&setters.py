 # Getters & Setters

class Mno:
    def __init__(self, w:float):
        self._w = w

    @property
    def w(self):          # accessor / getter
        return self._w

    @w.setter
    def w(self, new_w:float):
        if not isinstance(new_w, float):
            raise TypeError
        else:
            self._w = new_w
            





obj2= Mno(5.5)

obj2.w()

print(obj2.w)

class Xyz:
    def __init__(self):
        self.__a = []
        self.__b = set()
        self.__c =  {}

    def __append_to_a(self, value:int):
        if value:
            self.__a.append(value)

    def __add_to_b(self, value:float):
        if value:
            self.__b.add(value)

    def __update_to_c(self, key_value:dict):
        if key_value:
            self.c.update(key_value)


    def add_element(self, data:any):
        if isinstance(data, int):
            self.__append_to_a(data)
        
        elif isinstance(data, float):
            self.__add_to_b(data)

        elif isinstance(data, dict):
            self.__update_to_c(data)

        else:
            raise ValueError("We take only Int, Float and dicts")
        

    @property
    def a(self):
        return self.__a
    
    @property
    def b(self):
        return self.__b

    @property
    def c(self):
        return self.__c

    def get_a_b_c(self):
        return f"{self.__a}\n{self.__b}\n{self.__c}"
    
    def add_multiple_elements(self, dataset:list):
        for i in dataset:
            # if isinstance(i, int):
            #     self.__append_to_a(i)
            # elif isinstance(i, float):
            #     self.__add_to_b(i)
            # elif isinstance(i, dict):
            #     self.__update_to_c(i)

            # else:
            #     pass
            self.add_element(i)


obj1 = Xyz()

# obj1.__append_to_a(4)
# print(obj1.a)

# obj1.add_to_b(100)
# print(obj1._b)

# obj1.update_to_c({1:1})
# print(obj1.c)


# obj1.add_element(5)
# obj1.add_element(5.5)
# obj1.add_element({2:4})


# print(obj1.a)
# print(obj1._b)
# print(obj1.c)


obj1.add_element(2)
obj1.add_element(4.4)
obj1.add_element({3:9})


obj1.add_multiple_elements([12, 33.2, 0, 67.54, -10, -90.000, {'App':'App', 'Key':'Key'}])

print(obj1.get_a_b_c())


# Write a class with method which takes varible 
# length key word arguments where key is studentname 
# and value is marks.

# This method will return all the passed students list in
# descending order.
# CRITERIA TO BE PASSED -> 40 or above 40 marks.
# NOTE: Marks should not be more than 100.