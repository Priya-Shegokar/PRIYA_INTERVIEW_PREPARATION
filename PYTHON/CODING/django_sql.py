# ======= department wise second max salary (used partition by ) =======
# select salary from
# (select salary, dense_rank() over (partition by department order by salary desc) as rank
# from emp) as max_salary
# where rank =2;


# # =========== apply index =======
# create index <index_name> on table_name(column1,column2);
# create unique index <index_name> on table_name(column1);
#
# ======== drop index ======
# drop index <index_name> on table_name;

# ======= To find duplicates =======
# select email, count(email) as count from emp
# group by email
# having count(email)>1;

# OR

# select first_name, last_name, count(*)
# from emp
# group by first_name,last_name
# having count(*)>1

# ======================================================

# seven_days_ago = timezone.now() - timedelta(days=7)
#
# # Query
# top_posts = (
#     Post.objects
#     .filter(likes__created_at__gte=seven_days_ago)
#     .annotate(num_likes=Count('likes'))
#     .order_by('-num_likes')[:3]
# )

# easebuzz
# ORM query to get all users who haven’t created any posts.
# User.objects.filter(post__isnull=True)
# User.objects.exclude(id__in=[1, 2, 3])


# select userid,sum(login_count),sum(logout_count)
# from user
# group by userid;

# def is_unique_char(mystr):
#     if len(list(mystr)) == len(set(mystr)):
#         return True
#     else:
#         return False
#
#
# # ======= persistant ===
#
# mystr = "fabbccdeef"
# mydict = {}
# for i in range(len(mystr)):
#     for j in range(i + 1, len(mystr)):
#         if is_unique_char(mystr[i:j]):
#             if len(mystr[i:j]) in mydict:
#
#                 mydict[len(mystr[i:j])].append(mystr[i:j])
#             else:
#                 mydict[len(mystr[i:j])] = []
#                 mydict[len(mystr[i:j])].append(mystr[i:j])
#
# longest_str = sorted(mydict.items(), key=lambda x: x[1], reverse=True)
# # print(longest_str)
# print(longest_str[0][1])