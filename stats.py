from collections import Counter


def get_num_words(text):
  parsed = text.split()
  return len(parsed)

def sort_on(items):
  return items["count"]

def create_sortable_list(dict):
  sorted_list = []
  for k, v in dict.items():
    sorted_list.append({"char": k, "count": v})
  
  sorted_list.sort(reverse=True, key=sort_on)
  return sorted_list


def count_chars(full_text):
  full_text = full_text.lower();
    # filter out any whitespace characters
  chars = (c for c in full_text if c.isalpha())
  chardict = dict(Counter(chars))
  sortedlist = create_sortable_list(chardict)
  
  return sortedlist