import itertools

# --- ข้อมูลกราฟ ---
TH_ROADS = {
    "Bangkok": {
        "Ayutthaya": 80, "NakhonPathom": 60, "Chonburi": 85,
        "Kanchanaburi": 130, "HuaHin": 200, "Saraburi": 110
    },
    "Ayutthaya": {"Bangkok": 80, "Saraburi": 75, "Phitsanulok": 330},
    "NakhonPathom": {"Bangkok": 60, "Kanchanaburi": 95},
    "Kanchanaburi": {"NakhonPathom": 95, "Bangkok": 130},
    "Chonburi": {"Bangkok": 85, "Pattaya": 50, "Rayong": 80},
    "Pattaya": {"Chonburi": 50, "Rayong": 65},
    "Rayong": {"Pattaya": 65, "Chonburi": 80},
    "HuaHin": {"Bangkok": 200},
    "Saraburi": {"Bangkok": 110, "Ayutthaya": 75, "NakhonRatchasima": 170},
    "NakhonRatchasima": {"Saraburi": 170, "KhonKaen": 200},
    "KhonKaen": {"NakhonRatchasima": 200, "UdonThani": 110},
    "UdonThani": {"KhonKaen": 110},
    "Phitsanulok": {"Ayutthaya": 330, "ChiangMai": 370},
    "ChiangMai": {"Phitsanulok": 370},
}

# --- โครงสร้าง Node และ Problem ---
class Node:
    def __init__(self, state, parent=None, path_cost=0, depth=0):
        self.state = state
        self.parent = parent
        self.path_cost = path_cost
        self.depth = depth

    def get_path(self):
        node, path_back = self, []
        while node:
            path_back.append(node.state)
            node = node.parent
        return list(reversed(path_back))

    def is_cycle(self):
        ancestor = self.parent
        while ancestor:
            if ancestor.state == self.state:
                return True
            ancestor = ancestor.parent
        return False

class Problem:
    def __init__(self, initial, goal, graph):
        self.initial = initial
        self.goal = goal
        self.graph = graph

    def is_goal(self, state):
        return state == self.goal

    def expand(self, node):
        children = []
        for neighbor, distance in self.graph.get(node.state, {}).items():
            child = Node(
                state=neighbor,
                parent=node,
                path_cost=node.path_cost + distance,
                depth=node.depth + 1
            )
            children.append(child)
        return children

# --- 1. Depth-Limited-Search (จากโค้ดเดิม) ---
def depth_limited_search(problem, limit):
    frontier = [Node(problem.initial)] 
    result = "failure"

    while frontier:
        node = frontier.pop()
        
        if problem.is_goal(node.state):
            return node
            
        if node.depth > limit:
            result = "cutoff"
        elif not node.is_cycle():
            for child in problem.expand(node):
                frontier.append(child)
                
    return result

# --- 2. Iterative-Deepening-Search (สร้างใหม่ตาม Pseudocode) ---
def iterative_deepening_search(problem):
    # itertools.count() จะนับ 0, 1, 2, 3... ไปเรื่อยๆ จนถึง ∞
    for depth in itertools.count(): 
        print(f"🔍 ทดลองค้นหาที่จำกัดความลึก (Depth Limit): {depth}")
        
        result = depth_limited_search(problem, depth)
        
        # ถ้าผลลัพธ์ไม่ใช่ cutoff (นั่นคือเจอเป้าหมาย หรือหาจนทั่วแล้วไม่เจอจริงๆ)
        if result != "cutoff":
            return result

# --- การเรียกใช้งาน ---
if __name__ == "__main__":
    start_city = "Pattaya"
    goal_city = "UdonThani"
    
    problem = Problem(start_city, goal_city, TH_ROADS)
    
    print("🚀 เริ่มการค้นหาด้วย Iterative Deepening Search...\n")
    result_node = iterative_deepening_search(problem)

    print("\n--- สรุปผลการค้นหา ---")
    if isinstance(result_node, Node):
        path = result_node.get_path()
        cost = result_node.path_cost
        print(f"🎯 ค้นหาเป้าหมายสำเร็จ!")
        print(f"🚗 เส้นทาง: {' ➔ '.join(path)}")
        print(f"📏 ระยะทางรวม: {cost} กิโลเมตร")
        print(f"พบที่ระดับความลึก: {result_node.depth}")
    else:
        print(f"❌ ค้นหาไม่พบ: สถานะการค้นหาจบลงด้วย '{result_node}'")
