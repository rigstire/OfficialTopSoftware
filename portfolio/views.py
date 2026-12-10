from django.shortcuts import render

def portfolio_view(request):
    return render(request, "portfolio.html")


# Photo and video portfolio (/portfolio/media).
# Each card is one line of data so wording can be changed without touching the template.
# "video" cards play a short muted clip; "image" cards show a photo.
MEDIA_SECTIONS = [
    {
        "tag": "Event videography",
        "cards": [
            {"image": "media/event-two-cameras.jpg", "title": "Multi-camera conference coverage",
             "text": "Two cinema cameras covering the stage and screens at a large conference."},
            {"image": "media/event-camera-stage.jpg", "title": "Speaker events",
             "text": "Broadcast camera with a director's monitor, set and ready before the speaker walks on."},
            {"image": "media/event-monitor-speaker.jpg", "title": "Podium speeches",
             "text": "Clean, steady framing on the speaker from the back of the room."},
            {"image": "media/event-telephoto.jpg", "title": "Long-lens ballroom coverage",
             "text": "Telephoto camera for tight shots of the stage without getting in the audience's way."},
            {"video": "media/clip-event-stage.mp4", "poster": "media/clip-event-stage-poster.jpg",
             "title": "Stephen Harper keynote",
             "text": "Former Canadian Prime Minister Stephen Harper on stage, filmed from our camera position on the floor."},
        ],
    },
    {
        "tag": "Live streaming and switching",
        "cards": [
            {"image": "media/live-switching.jpg", "title": "Live multi-camera switching",
             "text": "Remote cameras, a multiview and a switcher, cutting the program live while every angle records."},
            {"video": "media/clip-studio-control.mp4", "poster": "media/clip-studio-control-poster.jpg",
             "title": "Control desk during a live interview",
             "text": "Program monitor, audio board and cameras running together during a studio interview."},
        ],
    },
    {
        "tag": "Studio production",
        "cards": [
            {"image": "media/studio-two-chairs.jpg", "title": "Interview set",
             "text": "Two-camera interview setup with teleprompter, boom mic and soft lighting."},
            {"image": "media/studio-desk.jpg", "title": "Desk shoots to camera",
             "text": "Teleprompter, key light and two cameras for a presenter at the desk."},
            {"image": "media/location-interview.jpg", "title": "On-location interviews",
             "text": "A portable interview setup built in a hotel hallway: two cameras, light and backdrop."},
            {"video": "media/clip-studio-interview.mp4", "poster": "media/clip-studio-interview-poster.jpg",
             "title": "Studio interview in progress",
             "text": "Behind the scenes of a two-person studio conversation."},
        ],
    },
    {
        "tag": "Wedding photography",
        "cards": [
            {"image": "media/wedding-1.jpg", "title": "Couple portraits",
             "text": "The bride and groom sharing a laugh in front of the floral backdrop."},
            {"image": "media/wedding-2.jpg", "title": "The dip",
             "text": "A candid moment between the newlyweds, caught mid-laugh."},
            {"image": "media/wedding-3.jpg", "title": "Quiet moments",
             "text": "A kiss on the cheek in soft evening light."},
        ],
    },
    {
        "tag": "Prom photography",
        "cards": [
            {"image": "media/prom-1.jpg", "title": "Prom couples",
             "text": "Walking hand in hand with the sun behind them."},
            {"image": "media/prom-2.jpg", "title": "Posed portraits",
             "text": "Corsage, boutonniere and big smiles in golden-hour light."},
            {"image": "media/prom-3.jpg", "title": "Individual portraits",
             "text": "A close-up portrait in warm evening sun."},
        ],
    },
    {
        "tag": "Photography",
        "cards": [
            {"image": "media/photo-capitol-night.jpg", "title": "Night and landmark photography",
             "text": "The U.S. Capitol at night, framed by autumn trees."},
            {"image": "media/photo-farm.jpg", "title": "Outdoor and lifestyle photography",
             "text": "Natural light on location."},
        ],
    },
    {
        "tag": "Video editing",
        "cards": [
            {"image": "media/editing-timeline.jpg", "title": "Editing and color",
             "text": "Cutting, color correction, logos and sound, finished and ready to post."},
        ],
    },
]


def media_portfolio_view(request):
    return render(request, "media_portfolio.html", {"sections": MEDIA_SECTIONS})
