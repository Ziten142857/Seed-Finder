from z3 import *

def find_repeating_seeds(X, Y, limit=10):
    print(f"Finding Condition: {X}*a + {Y}*b")
    
    s = Solver()
    S0 = BitVec('S0', 48)
    
    multiplier = 0x5deece66d
    addend = 0xb
    mask = (1 << 48) - 1
    
    def next_seed(seed):
        return (seed * multiplier + addend) & mask
    
    def next_long(seed_state):
        s1 = next_seed(seed_state)
        v1_32 = Extract(47, 16, s1)
        v1_64 = SignExt(32, v1_32)
        
        s2 = next_seed(s1)
        v2_32 = Extract(47, 16, s2)
        v2_64 = SignExt(32, v2_32)
        
        long_val = (v1_64 << 32) + v2_64
        return long_val, s2

    a_val, state_after_a = next_long(S0)
    a_odd = a_val | 1
    
    b_val, state_after_b = next_long(state_after_a)
    b_odd = b_val | 1
    
    X_bv = BitVecVal(X, 64)
    Y_bv = BitVecVal(Y, 64)
    
    blocks = 16
    formula = blocks * (X_bv * a_odd + Y_bv * b_odd)
    
    s.add(Extract(47, 0, formula) == 0)
    
    found_count = 0
    while s.check() == sat and found_count < limit:
        m = s.model()
        seed_internal = m[S0].as_long()
        
        original_seed = seed_internal ^ multiplier
        
        print(f"[{found_count + 1}] {original_seed}")
        
        s.add(S0 != seed_internal)
        found_count += 1
        
    if found_count == 0:
        print("Seed Not Exist")

if __name__ == "__main__":
    find_repeating_seeds(1, 3, limit=1)
  
# (a, b, 찾을 시드 개수) 형식으로 입력
