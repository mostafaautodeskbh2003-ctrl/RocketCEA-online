from rocketcea.cea_obj import CEA_Obj

# إنشاء كائن لمحرك صلب بالوقود AP/Al/HTPB
srm = CEA_Obj(chem_name='AP-Al-HTPB')

# مثال: حساب خصائص الاحتراق عند الضغط 7 MPa
Pc = 7.0  # MPa
gamma = srm.get_Chamber_gamma(Pc, eps=1.0)
cstar = srm.get_Chamber_Cstar(Pc, eps=1.0)
isp = srm.estimate_Average_Isp(Pc, eps=1.0, MR=3.5)

print(f"Gamma: {gamma}")
print(f"C* (m/s): {cstar}")
print(f"Isp (s): {isp}")
