public class Solution {
    public int[] TopKFrequent(int[] nums, int k) {
        var kvp = new Dictionary<int, int>();
        foreach(var num in nums){
            if(kvp.TryGetValue(num, out int count))
            {
                kvp[num] = count + 1;
            }
            else
            {
                kvp[num] = 1;
            }
        }

        var buckets = new List<int>[nums.Length+1];
        foreach(var (num,freq) in kvp)
        {
            if(buckets[freq] == null)
            {
                buckets[freq] = new List<int>();
            }
            buckets[freq].Add(num);
        }

        var res = new int[k];
        int index = 0;
        for(int i = nums.Length; i >= 1 && index < k; i--)
        {
            if(buckets[i] == null) continue;
            foreach(var c in buckets[i]){
                res[index++] = c;
                if(index == k) break;
            }
        }

        return res;
    }
}
