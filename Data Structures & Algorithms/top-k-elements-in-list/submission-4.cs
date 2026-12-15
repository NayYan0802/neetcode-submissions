public class Solution {
    public int[] TopKFrequent(int[] nums, int k) {
        var kvp = new Dictionary<int,int>();
        foreach(var num in nums){
            if(kvp.TryGetValue(num, out int value))
            {
                kvp[num] = value+1;
            }
            else
            {
                kvp[num] = 1;
            }
        }
        var sorted = kvp.OrderByDescending(x => x.Value).Take(k);
        return sorted.Select(x => x.Key).ToArray();
    }
}
