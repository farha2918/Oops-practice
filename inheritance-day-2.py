 # class A:
#     def m1(self):
#         print("Hello from A")

# class B:
#     def m2(self):
#         print("Hello from B")

# class C:
#     def m3(self):
#         print("Hello from C")

# class D(A, B, C):
#     def m4(self):
#         print("Hello From D")


# obj1 = D()
# # obj1.m4()
# # obj1.m3()
# # obj1.m2()
# # obj1.m1()
# print(D.mro())

#---------------------------------------------

# class A:
#     def m1(self):
#         print("Hello from A")

# class B(A):
#     def m2(self):
#         print("Hello from B")

# class C(B):
#     def m3(self):
#         print("Hello from C")

# class D(C):
#     def m4(self):
#         print("Hello From D")


# obj2 = D()
# # obj2.m1()
# # obj2.m2()
# # obj2.m3()
# # obj2.m4()


# # Method Resolution Order:-

# print(D.mro())

#---------------------------------------------


# class A:
#     def m1(self):
#         print("Hello from A")

# class B:
#     def m2(self):
#         print("Hello from B")

# class C:
#     def m3(self):
#         print("Hello from C")


# class D:
#     def m1(self):
#         print("Hello from D")

# class E(A, B):
#     def m2(self):
#         print("Hello from E")

# class F(C, D):
#     def m3(self):
#         print("Hello from F")

# class G(E, F):
#     def m1(self):
#         print("Hello from G")


# obj3 = G()
# print(G.mro())


#-------------------------------------