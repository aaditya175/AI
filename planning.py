state = {
    "flat_on_axle": True,
    "spare_in_boot": True,
    "spare_on_axle": False
}

def remove_flat(state):
    if state["flat_on_axle"]:
        print("Remove flat tyre from axle")
        state["flat_on_axle"] = False

def remove_spare(state):
    if state["spare_in_boot"]:
        print("Remove spare tyre from boot")
        state["spare_in_boot"] = False

def put_spare(state):
    if not state["flat_on_axle"] and not state["spare_in_boot"]:
        print("Put spare tyre on axle")
        state["spare_on_axle"] = True

def goal_test(state):
    return state["spare_on_axle"]

def solve():
    remove_flat(state)
    remove_spare(state)
    put_spare(state)

    if goal_test(state):
        print("Goal Reached: Car ready to move")

solve()