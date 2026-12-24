'''
find most common element: b

[b___ b___]
abbccdd
freq:
- b: 4
- c: 2
- d: 2
- a: 1

[bca_ bc__ bd__ bd__]

when is it impossible?
when most frequent > all other chars + 1

'''



class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        most_frequent_char, max_freq = counts.most_common(1)[0]

        # end early if impossible
        if max_freq > sum(counts.values()) - max_freq + 1:
            return ""

        slots = [[most_frequent_char] for _ in range(max_freq)]
        fill_ins = []
        for char, freq in counts.items():
            if char != most_frequent_char:
                fill_ins.extend([char] * freq)
        
        for i in range(len(fill_ins)):
            char = fill_ins[i]
            slots[i % len(slots)].append(char)
        
        return "".join("".join(slot) for slot in slots)



