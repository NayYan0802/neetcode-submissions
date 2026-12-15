public class Solution {
    public List<List<string>> GroupAnagrams(string[] strs) {
        var result = new Dictionary<string, List<string>>();
        foreach(var str in strs){
            string key = GetKey(str);
            if(!result.TryGetValue(key, out var list)){
                list = new List<string>();
                result[key] = list;
            }
            list.Add(str);
        }
        return result.Values.ToList();
    }

    private string GetKey(string input){
        var count = new int[26];
        foreach(var c in input){
            count[c - 'a']++;
        }
        return string.Join(",",count);
    }
}