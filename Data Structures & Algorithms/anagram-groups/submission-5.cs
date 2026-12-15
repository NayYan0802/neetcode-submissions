public class Solution {    
    public List<List<string>> GroupAnagrams(string[] strs) {
        var result = new List<List<string>>();
        for(int i = 0; i < strs.Length; i++){
            bool found = false;
            for(int j = 0; j < result.Count; j++){
            if(IsAnagram(result[j][0], strs[i]))
            {
                result[j].Add(strs[i]);
                found = true;
                break;
            }            
            }
            if(!found){
                result.Add(new List<string> {strs[i]});
            }
        }
        return result;
    }

    private bool IsAnagram(string input, string compare){
        if(input.Length != compare.Length) return false;
        int[] count = new int[26];
        for(int i = 0; i<input.Length; i++){
            count[input[i] - 'a']++;
            count[compare[i] - 'a']--;
        }
        return count.All(c => c==0);
    }
}
