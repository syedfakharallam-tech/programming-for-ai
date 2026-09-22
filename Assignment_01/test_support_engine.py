from support_engine import classify_support,formate_message

assert classify_support(59.9,90,0)=="High priority"
assert classify_support(60,90,4)=="High priority"
assert classify_support(74.9,90,0)=="Moderate priority"
assert classify_support(75,59.5,0)=="Moderate priority"
assert classify_support(90,90,2)=="Moderate priority"
assert classify_support(75,60,1)=="Routine monitoring"
assert classify_support(100,100,0)=="Routine monitoring"

print("All test passed")