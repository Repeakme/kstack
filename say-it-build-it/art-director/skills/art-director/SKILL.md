---
name: "art-director"
description: "Make visual work look professionally designed by studying real references first: 3D and game models, characters, scenes, websites, app screens, animations, posters, logos, UI, or generic-looking results."
---

# Art Director

Working from memory gives you the average of everything, which is why it looks generic. Real references show what you'd never think to include. Look first, decide what you'll take, then build and compare by eye.

Protect the core of the person's idea. Around it, have a point of view and invent freely.

**Size it.** An icon or a small tweak: 3 references, one look, done. A normal piece: the steps below. A set or a whole world: get one piece right first, then use it as the reference for the rest.

## 1. Read the brief

In a few lines: what it is, who sees it and at what size, three feeling words, the style, what it must do (game engine, phone, print), and what they'd hate. If they gave images, those come first. Turn each feeling word into something visible: "cozy" becomes low warm light, rounded worn edges, small lived-in clutter.

## 2. Hunt for references, and really look

Collect 6-12 images in four piles:

| Pile | Answers | Look for |
|---|---|---|
| **Truth** | How is the real thing built? | Photos from several angles, close-ups of joints and wear |
| **Feel** | What does the mood look like? | Film stills, places, weather, paintings, photography |
| **Craft** | How do the best makers solve this in this medium? | Top work of the same kind and style |
| **Wildcard** | What would nobody expect? | A different field: insects for a robot, theatre posters for an app |

Where to look:

- **Truth:** Wikipedia and Wikimedia Commons files, Flickr, museum and maker sites
- **Games and 3D:** ArtStation, Sketchfab, 80.lv breakdowns, Blender Studio
- **Websites:** Awwwards, Godly, SiteInspire, Land-book. **Apps:** Mobbin, Page Flows, Refero, App Store screenshots
- **Graphic design:** Fonts In Use, Behance, It's Nice That. **Motion:** Motionographer, Vimeo, title sequences

Search text only to find pages. Then **open the images with a browser and screenshot them** into a `refs/` folder, so you can see them and compare later. If a site blocks you or asks for a human check, leave it and use another. If you can't view images at all, say so and ask the person for two or three.

## 3. Take notes a builder could use

For each image, write what you *see*, not what you know:

- **Proportions as ratios** ("bill is as long as the body is deep"), and the outline in a few words
- **Colours sampled from the saved file** with a script, not guessed
- **Surprises:** at least 5 things across the set you would have got wrong or left out. These matter most
- **What to steal:** one principle per image, never the image itself

## 4. Decide the look

Write a one-page `STYLE.md` before building:

- **The idea in one sentence**, and the one thing people will remember
- **Shape language**, and how far to exaggerate the truth. For stylized work, push the 2-3 features that make it recognisable and simplify the rest
- **Palette:** 4-6 colours with rough shares, such as 60/30/10, and where the accent goes
- **Light, material, edges, type or motion**, whichever apply
- **Where detail goes and where the eye rests**
- **Not this:** the 3 clichés everyone reaches for, including your own first idea if it's one

**Then check the fit.** Someone reading only the request should see your idea and say "yes, that". A fresh idea that fits worse loses to a familiar one done well. When they pull apart, keep the familiar subject and make its treatment fresh.

**Don't marry the first look.** When the pose, layout or mood is still open, make 2-3 clearly different versions in plain grey, at the same size and from the same camera. Show them side by side and let the person pick when it's a matter of taste. Then bring over the best part of the ones that lost. Skip this when the look is already approved: approved parts are locked.

## 5. Pick the tools

Use the best thing actually available here, and check what works before planning around it. If you're unsure what people use now, search for recent advice from working artists and AI users.

- **3D:** Blender through Python (`bpy`) or a Blender connector. Export GLB for games. For organic shapes, AI generators such as Meshy, Tripo, Rodin or Hunyuan3D may be faster, then clean up the mesh
- **Web, apps, motion:** HTML, CSS, SVG, canvas, three.js, a real type pairing
- **Graphics:** SVG, or an image tool if one is connected

Suggest a paid or outside tool only when it would clearly beat this, say why, and ask before signing up or spending.

## 6. Build big to small, looking at every pass

1. **Silhouette and layout.** Flat grey, no detail. Would someone know what it is from the outline alone, and at thumbnail size? Fix this before going on, because detail can't rescue it.
2. **Medium shapes.** Parts, structure, rhythm. Things should look like they were built or grown: thickness, overlap, weight, support.
3. **Colour, material and light,** from the palette.
4. **Small detail,** only where the eye should stop. Uneven, purposeful, telling a story.
5. **Motion,** if any: anticipation, overlap, easing, and stillness between.
6. **Take away.** Rich ideas tend to come out busy, dark and cramped. Squint: the main thing should still win. Quiet any texture behind text, remove what isn't earning its place, and give small or crowded parts room.
7. **Check the joins.** Zoom in where things meet: heads on necks, wings on bodies, hands on objects, ropes, wires, labels over pictures. Loose or stuck-on joins are what make good work look amateur.

After each pass, render or screenshot it and put it **side by side with the references in one image**. List the 5 biggest differences that hurt it, with numbers, and fix those.

**Keep it or go back.** Save every version, and compare the new one with the best so far at the same size, camera and light. If it isn't clearly better, return to the best one and try a *different* change. Never stack a new fix on a version that lost. Say which parts may change; everything else must look the same.

**Two fixes failed on the same complaint?** Stop fixing. Write down what both took for granted ("it has to be chibi", "the face is the problem") and test that. If a fix can't be seen at thumbnail size, the cause is probably bigger: pose, light, background or proportions.

**Look at it where it will live.** A nice render isn't proof. Check it in the game, page or feed, at real size, with the effects and interface on top. Not checked there? Say so.

By kind:

- **3D and game models:** real-world scale, origin at the base, bevels that catch light, no floating or clashing parts, sensible triangle count, one shared palette across a set. Check front, side, back and three-quarter views. Creatures need curved, connected forms, not stacked balls, and a strong pose with weight. Finish the whole body: a great head on weak legs, hands or tail reads as unfinished. Give animated ones a rig and the moves the game needs. Present on a simple ground with warm key and cool fill light
- **Websites and apps:** one strong visual idea, not a row of cards. Type with character, clear order, real words, working states, 375px and desktop. A new way to interact also needs a plain, obvious one beside it. Motion supports the idea and respects reduced motion
- **Animation:** strong poses first, then timing. Give the big moment time to land. Look at a strip of frames, not one, and watch it play
- **Graphics:** one focal point, tested at the smallest size and in one colour

## 7. Get fresh eyes

If the project has its own judging rules or pass mark, follow those instead of this section.

The builder is a poor judge of its own work. Send a critic who hasn't seen the process: the person's exact words, the references and the renders. Ask for at most 5 problems, worst first, each with where it is and a fix in numbers, plus what must not change. Fix, compare with the last version, keep the winner. Up to 3 rounds, and stop when changes stop being visible.

**If scores are wanted:** use judges who had no part in making it, and new ones each round. Show the new version beside the last one without saying which is which, and don't tell them the pass mark. Report every score, including the low one, with what keeps it from being higher. Never ask again just to get a better number.

If you can't start agents, look at your renders small, mirrored and in grey, and answer the same questions.

## 8. Hand over

Show the picture first, then the files. Say the idea, the 2-3 things you learned from references that shaped it, what you invented, what's weak, and list the references with links. Take principles, never copy someone's design, character or brand.