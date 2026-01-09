import redis as rd

try:
    r = rd.Redis(host='localhost', port=6379, decode_responses=True)

    r.set('foo', 'bar')

    # print(r.get('foo'))

    hash1 = r.hset("car:1", mapping=
                   {
                       "name": "BMW",
                       "model": "X1",
                       "wheels": "20 inches"
                   })
    
    # print(type(r.hgetall("car:1")))

    # print(r.hmget("car:1", ["name", "model"]))

    # print(r.hget("car:1", "wheels"))

    # res1 = r.xadd("race:france", {"rider": "Castilla", "speed":30.4, "position": 1, "location_id": 1})

    # print(res1)

    # res2 = r.xadd("race:france", {"rider": "Norem", "speed": 28.3, "position": 3, "location_id": 1})
    # res3 = r.xadd("race:france", {"rider": "Pickett", "speed": 29.7, "position": 2, "location_id": 1})

    # print(f'{res2}\n{res3}')

    res4 = r.xrange("race:france", "1767902614623-0", "+", 2)
    # print(res4)

    res5 = r.xread(streams={"race:france": 0}, count=2, block=3) #? Number of seconds to wait for a task if no task is there in the queue
    # print(res5)

    # res6 = r.xadd("race:france", {
    #     "rider": "Castilla",
    #     "speed": 29.9,
    #     "position": 1,
    #     "location_id": 2
    # })

    # print(res6)

    print(r.xlen("race:italy"))

    # print(r.xrange("race:france", "-", "+")) #! Return type is llist
    x = r.xrange("race:france", 1767902349647, 1767902614623)
    
    

    # print(r.xrange("race:france", "-", "+", 3))

    # res7 = r.xgroup_create("race:france", "france_riders", id="$", mkstream=True) #! Only creates a group iff a group exists or not
    # res19 = r.xgroup_create("race:italy", "italy_riders", id="$", mkstream=True)
    # print(res19)



    # print(type(res7))
    # r.xadd("race:italy", {"rider" : "Castilla"})
    # r.xadd("race:italy", {"rider": "Royce"})
    # r.xadd("race:italy", {"rider": "Sam"})
    # r.xadd("race:italy", {"rider": "Norem"})

    # res10 = r.xreadgroup("italy_riders", "Alice", streams={"race:italy" : ">"}, count=2)
    # #todo >: Fetching new tasks for the first time
    # #todo 0: Recovering tasks that the group started but did not finish that is after the crash
    # print(res10)

    # res11 = r.xack("race:italy", "italy_riders", "1767908362843-0")
    # print(res11)

    # print(r.xrange("race:italy", "-", "+"))

    #! Tells us the tasks which are in the consumer group

    # res12 = r.xreadgroup("italy_riders", "Alice", streams={"race:italy" : ">"}, count=2)
    # print(res12)

    # res13 = r.xadd("race:italy", {
    #     "rider": "Michael"
    # })

    # res14 = r.xreadgroup("italy_riders", "Alice", streams={"race:italy" : ">"}, count=2)
    # print(res14)

    #! Find out the pending tasks which are in the PEL

    # res15 = r.xpending("race:italy", "italy_riders")
    # print(res15)

    # res16 = r.xpending_range("race:italy", "italy_riders", "-", "+", 10)
    # print(res16)

    # print(r.xrange("race:italy", 1767933216603-0, 1767933216603-0)) #? Michael

    # print("Pending: " ,r.xpending_range("race:italy", "italy_riders", "-", "+", 100))

    #! XAUTOCLAIM: identifies the pending messages and transfers ownership of them to a consumer

    # res17 = r.xautoclaim("race:italy", "italy_riders", "Alice", 1, "1767908362847-0", 2)
    # print(res17)

    # res18 = r.xinfo_stream("race:italy")
    # print(res18)

    # res19 = r.xinfo_groups("race:italy")
    # print(res19)

    res20 = r.xinfo_consumers("race:italy", "italy_riders")
    print(res20)

    # r.xadd("race:italy", {"rider" : "Jones"}, maxlen=2)
    # r.xadd("race:italy", {"rider" : "Wood"}, maxlen=2)
    # r.xadd("race:italy", {"rider" : "Henshaw"}, maxlen=2)

    # print(r.xlen("race:italy"))

    # print(r.xrange("race:italy", "-", "+"))
    # r.xadd("race:italy", {"rider": "Smith"}, maxlen=2, approximate=False)

    print(r.xrange("race:italy", "-", "+"))



except rd.ConnectionError:
    print("Failed to connect to redis")
except Exception as err:
    print("Error is", err)