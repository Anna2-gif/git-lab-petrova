##x = float(input())
##y = float(input())
##r = 1
##
##if 0 <= x <= 2 and 1 <= y <= 2 and (x**2 + (y - 1)**2 >= r):
##    print("M1")
##elif -1 <= x <= 1 and 0 <= y <= 1 and ((x - 1)**2 + y**1) >= r and ((x + 1)**2 + y**2) >= r:
##    print("M2")
##elif -1 <= x <= 0 and -1 <= y <= 0 and (x + 1)**2 + y**2 <= r and x**2 + (y + 1)**2 <= r and x**2 + y**2 <= r:
##    print("M3")
##elif 0 <= x <= 2 and -1 <= y <= 0 and (x - 1)**2 + y**2 <= r and x**2 + (y - 1)**2 >= r:
##    print("M4")
##elif -1 <= x <= 0 and -2 <= y <= -1 and x**2 + (y - 1)**2 >= r:
##    print("M5")
##else:
##    print("Не попадает")


##x = float(input())
##y = float(input())
##
##y_okr1 = -3 + (9 - (x + 3)**2)**1/2
##y_okr2 = (1 - x**2)**1/2
##
##y1 = 1/4 * x
##y2 = 4 * x
##
##left = (y < -3 + (9 - (x + 3)**2)**1/2 and (y > 1/4 * x))
##right = (y < -3 + (9 - (x + 3)**2)**1/2 and (y < 4 * x))
##obl = (y < (1 - x**2)**1/2) and (y > 1/4 * x) and (y < 4 * x)
##
##    
##left_sn = (y > -3 + (9 - (x + 3)**2)**1/2 or (y < 1/4 * x))
##right_sn = (y > -3 + (9 - (x + 3)**2)**1/2 or (y > 4 * x))
##obl_sn = (y > (1 - x**2)**1/2) or (y < 1/4 * x) or (y > 4 * x)
##
##if left or right or obl:
##    print("точка М в серой области")
##elif left_sn or right_sn or obl_sn:
##    print("точка М снаружи")
##else: 
##    print("точка М лежит на границе")


##
##left_g = (
##    (y_okr1 == -3 + (9 - (x + 3)**2)**1/2 and (y1 > 1/4*x))
##    or (y_okr1 < -3 + (9 - (x + 3)**2)**1/2 and (y1 == 1/4*x))
##)
##right_g = (
##    (y_okr1 == -3 + (9 - (x + 3)**2)**1/2 and (y2 < 4*x))
##    or (y_okr1 > -3 + (9 - (x + 3)**2)**1/2 and (y2 == 4*x))
##)
##
##obl = (
##    (y_okr2 < (1 - x**2)**1/2) and (y1 > 1/4*x) and (y2 < 4*x)
##)
##obl_g = (
##    (y_okr2 == (1 - x**2)**1/2) and (y1 > 1/4*x) and (y2 < 4*x)
##    or (y_okr2 > (1 - x**2)**1/2) and (y1 == 1/4*x) and (y2 < 4*x)
##    or (y_okr2 > (1 - x**2)**1/2) and (y1 > 1/4*x) and (y2 == 4*x)
##)
##
##if left or right or obl:
##    print("точка М лежит в серой области")
##elif left_g or right_g or obl_g:
##    print("точка М лежит на границе серой области")
##else:
##    print("точка М не лежит в серой области")
##
##





















