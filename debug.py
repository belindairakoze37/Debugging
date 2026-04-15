def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
           record_ids.remove(record_id)
    return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]

         #TASK2
#1. Observation:
# The first skip happens at index 1 When 1 was removed from the list 
# and 3 which was at index 1 was moved to index
# 0 therefore, python ignored it because It knows that it had already removed the item was at index 0
# hence, the list shifts and 4 moves into its place,
# but the loop moves forward, skipping 4.

#2. Why:
# When you remove an item from a list, all the remaining items shift left.
# But the loop still moves to the next index.
# This makes it skip the element that just moved into the current position.

#3.Fixes:
#Fix 1 (in-place): Loop backwards using range(len-1, -1, -1). This way, removing
#items doesn’t affect the yet-to-be-visited indices.
#Fix 2 (immutable): Build a new list with only valid (even) IDs using a list comprehension.
          #TASK1
def clean_database(record_ids):
    # FIX 1: Modifying the original list by looping backwards
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)

    return record_ids

# Alternative FIX 2: Immutable approach (build a new list)
def clean_database_new(record_ids):
    return [record_id for record_id in record_ids if record_id % 2 == 0]

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print("Final List",cleaned)
print("Final Array:", cleaned)
# EXPECTED: [4, 6, 10]



