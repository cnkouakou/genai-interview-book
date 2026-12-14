# Q86: back-of-the-envelope sizing for an enterprise
# knowledge assistant. Every number is an assumption to
# state out loud in the interview. Prices are examples.
employees = 10_000
active_share = 0.40           # use it on a given day
questions_per_user = 6        # per active day
peak_factor = 4               # busiest hour vs average
work_hours = 9

tokens_in = 4_000             # system + chunks + history
tokens_out = 350
price_in, price_out = 2.50, 10.0    # USD per M tokens

docs = 2_000_000              # pages in the corpus
chunks_per_page = 2
dims, bytes_per = 1024, 4

daily_q = employees * active_share * questions_per_user
peak_qps = daily_q / (work_hours * 3600) * peak_factor
cost_day = daily_q * (tokens_in * price_in
                      + tokens_out * price_out) / 1e6
index_gb = docs * chunks_per_page * dims * bytes_per / 1e9

print(f"questions per day:  {daily_q:,.0f}")
print(f"peak load:          {peak_qps:.1f} questions/second")
print(f"model cost:         ${cost_day:,.0f}/day, "
      f"${cost_day * 22:,.0f}/month (22 work days)")
print(f"vector index:       {index_gb:.0f} GB "
      f"(+ graph overhead)")
