# Bugs - 
1) Broke: normalize_city function was comparing the input and the keys of the dictionary in a case sensitive manner which would lead to wrong results for inputs like "Pune" or "pune" 
fixed: Added lower() to normalize_city function to make the comparision case insensitive
2) Broke: the min_year function was returning the last element in the array and not the min element
fixed: modified return from int(nums[-1]) to min(map(int, nums)) so now it returns min element from the nums array instead of the last element
3) Broke: dedupe function was also doing case sensitive comparision 
fixed: normalize comparision using lower() for both LHS and RHS

# Reusability
Used the predefined load() function from the jobfeed/feed.py in the jobfeed/app.py so that the get_all_jobs API return all jobs without redeclaring the file open logic

# Search API and UI
Created both the search API which returns the filtered results based on the query parameters passed and also created UI with the given requirements with data/jobs.json data as the jobs feed. I can also integrate this backend and frontend but that was out of the scope for this assignment.