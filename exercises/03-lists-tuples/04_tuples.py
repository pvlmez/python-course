# Exercise 03.4: tuples

endpoints = [("10.0.0.1", 443), ("10.0.0.2", 22), ("10.0.0.3", 3389)]

# TODO 1: unpack the first endpoint into host and port, print "10.0.0.1:443"
# TODO 2: print the port of the last endpoint using indexing only
# TODO 3: swap the values of a and b in one line
a, b = "primary", "secondary"
# TODO 4: from the sorted hostnames, get first, the middle ones, and last with *
hosts = sorted(["WEB03", "DB01", "APP02", "FS04", "LB05"])
# TODO 5: print type(("WEB01")) and type(("WEB01",)). What is the difference?
# TODO 6: try endpoints[0][1] = 8443. What happens, and why?
