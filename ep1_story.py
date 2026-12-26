# items: (who, text[, id]) | float wait | "mark"
N="nar"
TITLE={"en":("MINA","AND THE LOST CLOUD"),"hi":("मीना","और खोया हुआ बादल"),"pa":("ਮੀਨਾ","ਤੇ ਗੁਆਚਿਆ ਬੱਦਲ")}
SC={}
SC['s01']=[1.0,(N,"High above the world, where the wind goes to sleep, there once lived a very small cloud."),0.6,
 (N,"He liked quiet things. Moonlight. Feathers. The sound of nothing at all."),0.5,
 (N,"Until, one night..."),0.3,"boom",1.6,"fall",3.2,"title",7.0]
SC['s02']=[0.8,(N,"Down below, there was a little town called Dustybrook. And Dustybrook had a problem."),0.4,
 (N,"It had not rained for one hundred days."),0.5,"fount",(N,"The fountain was empty. The flowers had flopped."),0.4,
 "ducks",(N,"And the ducks had started taking the bus."),2.6,
 "mayor",1.2,('mayor',"Citizens of Dustybrook! I, Mayor Barnaby Bumble, have a plan!"),0.3,
 ('mayor',"We will all look up at the sky... and frown at it!"),0.3,"frown",1.5,
 ('mayor',"Harder!"),1.2,('ann',"It isn't working, Mayor Bumble."),0.3,('mayor',"Then we shall frown again tomorrow!"),0.9,
 "mina",(N,"But one girl never frowned at the sky. Her name was Mina. And every single day, she wore her raincoat. Just in case."),0.4,
 ('mina',"Today could be the day!"),0.3,('toby',"You said that yesterday."),0.25,('mina',"And yesterday, it could have been!"),1.3]
SC['s03']=[1.0,('mina',"Good morning, Grandpa! How is the last sunflower?"),0.3,
 ('gus',"Thirsty, my little sprout. She has one good leaf left. And I have one good knee. We make a fine pair."),0.4,
 ('mina',"The rain will come. I know it will."),0.4,
 ('gus',"Hope is like a seed, Mina. You have to keep it somewhere warm."),0.7,
 "sneeze",('puff',"Ah... ah... choo!"),0.8,('mina',"Grandpa? Did your socks just sneeze?"),0.4,('gus',"Well, they never have before."),0.5,
 "walk",1.9,"reveal",0.6,('puff',"Please don't shout!"),0.5,('mina',"I won't shout. I promise. Hello. I'm Mina."),0.4,
 ('puff',"I'm Puff. I'm a cloud. A small one."),0.4,('mina',"You are the most wonderful thing I have ever seen on a washing line."),0.6,
 ('puff',"I got lost. There was a big, loud, scary boom, and I fell right out of the sky. And now I can't find my way home."),0.5,
 ('mina',"Then you can stay with us, until we find it."),"hug",3.2]
SC['s04']=[0.8,(N,"Mina told only one person. Her best friend, Toby, who was excellent at secrets, and even better at snacks."),0.4,
 ('toby',"That's a cloud. Mina. That is a cloud!"),0.3,('mina',"His name is Puff."),0.3,('toby',"Can he, you know... rain?"),0.4,('puff',"I can try."),0.3,
 "strain",1.9,"drop1",1.3,('toby',"Well. That's one."),0.8,
 ('mina',"Let's practise! Think of waterfalls!"),"drop2",1.1,('mina',"Think of bathtubs!"),"drop3",1.1,('toby',"Think of soup!"),0.4,('puff',"Soup?"),0.6,
 ('toby',"Everybody likes soup! Look, I'll show you. You just relax, and you... whoa!"),"trip",1.7,
 ('toby',"Who turned off the lights?"),0.4,"laugh",('puff',"Ha ha ha! Hee hee hee!"),"rain",0.8,
 ('mina',"Puff! You're raining!"),0.3,('puff',"I am? I am! It happens when I laugh!"),0.4,('mina',"Look! Look at the sunflower!"),"grow",3.0,(N,"And from that day on, they practised laughing. Every single afternoon."),0.3,"play",9.0,
 "spy",1.0,('mayor',"A cloud! A real, live, rainy cloud!"),0.3,('mayor',"Oh, this is much better than frowning."),1.2]
SC['s05']=[0.8,(N,"Now, secrets are a little like clouds. They are very hard to hold on to."),0.4,
 "sneak",('puff',"What does that sign say?"),0.3,('mina',"It says, town fountain. When it rains, you can hear it singing."),0.5,
 "net",0.7,('mayor',"Aha! Got you!"),0.2,('puff',"Mina!"),0.3,('mina',"Puff! No!"),0.8,
 "jar",0.7,('mayor',"Citizens! I present my greatest plan yet. The Bumble Rain Machine!"),0.5,
 ('mina',"That is not a machine. That's Puff! Let him out!"),0.4,
 ('mayor',"Rain, little cloud! On the count of three. One! Two! Three! Rain!"),0.6,
 ('puff',"I can't. I'm scared."),0.4,('mayor',"Then be scared louder! Rain!"),0.4,
 ('ann',"He does look rather frightened, Mayor."),0.3,('toby',"He's only little!"),0.4,('mina',"You can't shout the rain out of somebody!"),0.3,('mayor',"Nonsense! I shout at everybody. He stays in that jar until he rains!"),0.6,
 "shrink",(N,"But the more the mayor shouted, the smaller Puff became."),2.0]
SC['s06']=[0.9,(N,"That night, when the whole town was asleep, two very small burglars climbed through a very small window."),0.5,
 ('toby',"I think I'm stuck."),0.3,('mina',"You're not stuck. It's your sandwiches."),0.4,"pop",1.5,('toby',"The sandwiches are fine."),0.7,
 "jar",('puff',"Mina? You came back!"),0.4,('mina',"Of course I came back. That's what friends do."),0.6,
 ('puff',"I'm getting smaller. Maybe I'm not a real cloud at all."),0.6,
 ('mina',"Puff, listen. When I'm sad, I feel small too. But it doesn't mean that I am small. It just means that I need somebody next to me."),0.5,
 ('toby',"Two somebodies. And a cheese sandwich."),0.4,('puff',"Hee hee hee!"),0.5,
 ('mina',"We are not going to make you rain. We are going to take you home."),0.5,"open",1.6,
 ('toby',"Lovely. One question. Home is up there. And we are down here."),0.4,('mina',"I know someone who can help."),0.5,
 "door",0.7,('mayor',"Who goes there? My cloud!"),0.2,('mina',"Run!"),1.0]
SC['s07']=[0.5,"run",1.5,('mayor',"Stop! Come back with my weather!"),0.3,('toby',"I was not built for running!"),0.4,
 ('puff',"He's catching up!"),0.4,('mina',"Toby! Throw him a sandwich!"),0.3,('toby',"Not the cheese one!"),0.3,('mina',"Toby!"),0.3,('toby',"Goodbye, old friend."),0.2,"throw",0.9,"slip",3.0,"tub",1.2,('gus',"Anybody need a lift?"),0.3,('mina',"Grandpa! Is that our bathtub?"),0.3,
 ('gus',"Well, nobody was using it! Hop in!"),0.3,"hop",2.4,"lift",0.9,('mayor',"Oh no you don't!"),"jump",2.6,"crash",1.4,
 ('mayor',"This fountain was a lot softer with water in it."),1.5]
SC['s08']=[0.8,(N,"Up they went. Past the rooftops, past the treetops, and past a very surprised owl."),0.3,"owl",
 ('owl',"Who?"),0.3,('toby',"Us!"),1.4,"past",1.0,"glide",7.0,('puff',"Mina? What if everybody up there forgot about me?"),0.5,('mina',"Nobody could ever forget a cloud like you."),1.0,"scared",
 ('toby',"Don't look down. Don't look down. I looked down!"),0.4,('mina',"Hold my hand, Toby."),0.4,('toby',"Aren't you scared?"),0.4,
 ('mina',"Very. But being brave doesn't mean you're not scared. It means you're scared, and you keep pedalling anyway."),0.4,
 ('gus',"Pedalling is good! Please do keep pedalling!"),0.9,
 ('puff',"There! I know that star! We're close to home!"),0.7,"rumble",1.8,('puff',"Oh no. That's it. That's the boom."),1.4]
SC['s09']=[0.8,(N,"And there, across the whole sky, stood the biggest, darkest storm that anyone had ever seen."),0.3,"b1",1.8,
 ('gus',"Hold on tight!"),0.2,('toby',"I would like to go home now, please!"),0.3,"b2",1.5,('puff',"It's coming to get me!"),0.5,
 ('mina',"Wait. Everybody, listen. Listen to the thunder."),0.5,"b3",('thun',"Puff!"),1.0,
 ('mina',"That isn't just a noise. It's a word."),0.6,"b4",('thun',"Puff!"),0.9,
 ('puff',"That's... that's my name."),0.7,('mina',"It was never angry, Puff. It's been calling you. All this time."),0.8,
 "breath",(N,"So the smallest cloud in the sky took the biggest breath of his life."),0.5,"shout",('puff',"I'm here! I'm over here!"),2.0]
SC['s10']=[0.6,"open",2.0,('thun',"Puff? Is that my little Puff?"),0.5,('puff',"Grandma?"),0.4,
 ('thun',"Oh, my darling! I have been calling you for one hundred days!"),0.4,"hug",2.2,
 ('puff',"I thought the boom was a monster."),0.5,
 ('thun',"That was only my laugh, sweetheart. I have always been a loud one. I am so sorry that I frightened you."),0.5,
 ('thun',"And I was so busy looking for you, that I forgot all about the rain."),0.8,
 ('thun',"Now, who are these brave little people in the bathtub?"),0.4,
 ('puff',"They're my friends. They didn't make me rain. They made me laugh."),0.6,
 ('thun',"Then we owe them a thank you. Tell me, do you know of a town that could use a little rain?"),0.5,
 ('toby',"Ma'am, you have no idea."),0.4,"ha",('thun',"Ha ha ha ha!"),1.6]
SC['s11']=[0.8,(N,"The next morning, Dustybrook was busy frowning."),0.3,('mayor',"One, two, three... frown!"),1.0,"drop",1.4,
 ('ann',"Mayor Bumble... look up!"),0.6,"rain",2.8,(N,"It rained on the rooftops. It rained on the flowers. It rained on absolutely everybody."),0.5,
 "dance",10.0,"ducks",(N,"And the ducks cancelled their bus passes."),2.2,"land",1.8,
 ('mayor',"Little cloud. I put you in a jar, and I shouted at you. That was wrong, and I am truly sorry."),0.6,
 ('puff',"Thank you. I forgive you. But I think you need a wash."),0.6,"soak",2.6,('mayor',"I suppose I deserved that."),0.4,"laugh",('puff',"Hee hee hee!"),1.6]
SC['s12']=[1.0,(N,"After that, everything grew. The garden grew. The town grew kinder. And the sunflower grew so tall, that Grandpa Gus had to wave to it from a ladder."),0.8,
 (N,"And whenever thunder rolled over Dustybrook, nobody hid under the bed."),0.3,"boom",1.2,(N,"They ran outside, and waved."),0.4,
 ('mina',"Good evening, Grandma Thunder!"),1.0,('puff',"Mina! Toby! Watch this! I learned a new trick!"),"snow",1.9,('toby',"Well. That's one."),1.3,
 "end",(N,"Because sometimes, the loud, scary thing in the dark, is only someone who loves you... calling you home."),3.0]
SC['s13']=[0.6,"end",4.0,"cred",(N,"Thank you for watching. And remember, always wear your raincoat. Just in case."),9.5]
