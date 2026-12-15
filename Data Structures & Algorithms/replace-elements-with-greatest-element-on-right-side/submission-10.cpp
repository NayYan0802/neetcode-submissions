class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        vector<int> result(arr.size());
        int high =-1,temp=-1;
        for(int i = arr.size()-1;i>=0;i--){
            temp = arr[i];            
            result[i]=high;
            high = max(high,temp);
        }
        return result;
    }
};