male(dashrat).
male(ram).
male(laxman).
male(Bharat).
male(shatrugna).

female(kaushalya).
female(kaikayi).
female(sumitra).

parent(dashrat,ram).
parent(kaushalya,ram).

parent(dashrat,bharat).
parent(kaikayi,bharat).

parent(dashrat,laxman).
parent(sumitra,laxman).

parent(dashrat,shatrugna).
parent(sumitra,shatrugna).


father(X,Y):- parent(X,Y), male(X).
mother(X,Y):- parent(X,Y), female(X).

children(X,Y):- parent(Y,X).

