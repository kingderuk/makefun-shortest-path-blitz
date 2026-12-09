import heapq
import os


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    entries = os.listdir(input_dir)
    in_name = next((f for f in entries if f.endswith(".in")), entries[0])
    in_path = os.path.join(input_dir, in_name)
    out_name = os.path.splitext(in_name)[0] + ".out"
    out_path = os.path.join(output_dir, out_name)

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n, m, q = nums[0], nums[1], nums[2]
    end_e = 3 + 3 * m

    adj = [[] for _ in range(n)]
    for u, v, w in zip(nums[3:end_e:3], nums[4:end_e:3], nums[5:end_e:3]):
        adj[u].append((v, w))

    ans = [-1] * q
    by_src = {}
    end_q = end_e + 2 * q
    for i, (s, t) in enumerate(zip(nums[end_e:end_q:2], nums[end_e + 1 : end_q : 2])):
        if s == t:
            ans[i] = 0
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [i]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [i]
                else:
                    lst.append(i)

    if by_src:
        shift = max(1, n.bit_length())
        mask = (1 << shift) - 1
        seen = [0] * n
        dist = [0] * n
        target_stamp = [0] * n
        stamp = 0
        heappush = heapq.heappush
        heappop = heapq.heappop

        for s, t_map in by_src.items():
            stamp += 1
            for t in t_map:
                target_stamp[t] = stamp
            remaining = len(t_map)

            seen[s] = stamp
            dist[s] = 0
            heap = [s]  # (0 << shift) | s == s

            while heap:
                x = heappop(heap)
                d = x >> shift
                u = x & mask
                if d > dist[u]:
                    continue
                if target_stamp[u] == stamp:
                    for idx in t_map[u]:
                        ans[idx] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if seen[v] != stamp or nd < dist[v]:
                        seen[v] = stamp
                        dist[v] = nd
                        heappush(heap, (nd << shift) | v)

    os.makedirs(output_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        if ans:
            f.write(("\n".join(map(str, ans)) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
