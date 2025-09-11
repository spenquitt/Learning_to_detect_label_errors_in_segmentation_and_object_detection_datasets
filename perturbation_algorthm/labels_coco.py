from collections import namedtuple

Label = namedtuple( 'Label' , ['name', 'id', 'supercategory', 'categoryId', 'color'])


labels = [
    #       name                      id     supercategory       catId     color
    Label(  'unlabeled'             ,  0 ,   'void'             , 0       , (255, 255, 255)     ),
    Label(  'person'                ,  1 ,   'person'           , 1       , (255, 0, 0)         ),
    Label(  'bicycle'               ,  2 ,   'vehicle'          , 2       , (255, 17, 0)        ),
    Label(  'car'                   ,  3 ,   'vehicle'          , 3       , (255, 34, 0)        ),
    Label(  'motorcycle'            ,  4 ,   'vehicle'          , 4       , (255, 51, 0)        ),
    Label(  'airplane'              ,  5 ,   'vehicle'          , 5       , (255, 76, 0)        ),
    Label(  'bus'                   ,  6 ,   'vehicle'          , 6       , (255, 94, 0)        ),
    Label(  'train'                 ,  7 ,   'vehicle'          , 7       , (255, 111, 0)       ),
    Label(  'truck'                 ,  8 ,   'vehicle'          , 8       , (255, 128, 0)       ),
    Label(  'boat'                  ,  9 ,   'vehicle'          , 9       , (255, 153, 0)       ),
    Label(  'traffic light'         , 10 ,   'outdoor'          , 10      , (255, 170, 0)       ),
    Label(  'fire hydrant'          , 11 ,   'outdoor'          , 11      , (255, 187, 0)       ),
    Label(  'stop sign'             , 12 ,   'outdoor'          , 13      , (255, 204, 0)       ),
    Label(  'parking meter'         , 13 ,   'outdoor'          , 14      , (255, 230, 0)       ),
    Label(  'bench'                 , 14 ,   'outdoor'          , 15      , (255, 247, 0)       ),
    Label(  'bird'                  , 15 ,   'animal'           , 16      , (246, 255, 0)       ),
    Label(  'cat'                   , 16 ,   'animal'           , 17      , (230, 255, 0)       ),
    Label(  'dog'                   , 17 ,   'animal'           , 18      , (204, 255, 0)       ),
    Label(  'horse'                 , 18 ,   'animal'           , 19      , (187, 255, 0)       ),
    Label(  'sheep'                 , 19 ,   'animal'           , 20      , (170, 255, 0)       ),
    Label(  'cow'                   , 20 ,   'animal'           , 21      , (153, 255, 0)       ),
    Label(  'elephant'              , 21 ,   'animal'           , 22      , (127, 255, 0)       ),
    Label(  'bear'                  , 22 ,   'animal'           , 23      , (110, 255, 0)       ),
    Label(  'zebra'                 , 23 ,   'animal'           , 24      , (93, 255, 0)        ),
    Label(  'giraffe'               , 24 ,   'animal'           , 25      , (76, 255, 0)        ),
    Label(  'backpack'              , 25 ,   'accessory'        , 27      , (51, 255, 0)        ),
    Label(  'umbrella'              , 26 ,   'accessory'        , 28      , (34, 255, 0)        ),
    Label(  'handbag'               , 27 ,   'accessory'        , 31      , (17, 255, 0)        ),
    Label(  'tie'                   , 28 ,   'accessory'        , 32      , (0, 255, 0)         ),
    Label(  'suitcase'              , 29 ,   'accessory'        , 33      , (0, 255, 26)        ),
    Label(  'frisbee'               , 30 ,   'sports'           , 34      , (0, 255, 43)        ),
    Label(  'skis'                  , 31 ,   'sports'           , 35      , (0, 255, 60)        ),
    Label(  'snowboard'             , 32 ,   'sports'           , 36      , (0, 255, 77)        ),
    Label(  'sports ball'           , 33 ,   'sports'           , 37      , (0, 255, 102)       ),
    Label(  'kite'                  , 34 ,   'sports'           , 38      , (0, 255, 119)       ),
    Label(  'baseball bat'          , 35 ,   'sports'           , 39      , (0, 255, 136)       ),
    Label(  'baseball glove'        , 36 ,   'sports'           , 40      , (0, 255, 153)       ),
    Label(  'skateboard'            , 37 ,   'sports'           , 41      , (0, 255, 179)       ),
    Label(  'surfboard'             , 38 ,   'sports'           , 42      , (0, 255, 196)       ),
    Label(  'tennis racket'         , 39 ,   'sports'           , 43      , (0, 255, 213)       ),
    Label(  'bottle'                , 40 ,   'kitchen'          , 44      , (0, 255, 230)       ),
    Label(  'wine glass'            , 41 ,   'kitchen'          , 46      , (0, 255, 255)       ),
    Label(  'cup'                   , 42 ,   'kitchen'          , 47      , (0, 238, 255)       ),
    Label(  'fork'                  , 43 ,   'kitchen'          , 48      , (0, 221, 255)       ),
    Label(  'knife'                 , 44 ,   'kitchen'          , 49      , (0, 204, 255)       ),
    Label(  'spoon'                 , 45 ,   'kitchen'          , 50      , (0, 178, 255)       ),
    Label(  'bowl'                  , 46 ,   'kitchen'          , 51      , (0, 161, 255)       ),
    Label(  'banana'                , 47 ,   'food'             , 52      , (0, 144, 255)       ),
    Label(  'apple'                 , 48 ,   'food'             , 53      , (0, 127, 255)       ),
    Label(  'sandwich'              , 49 ,   'food'             , 54      , (0, 102, 255)       ),
    Label(  'orange'                , 50 ,   'food'             , 55      , (0, 85, 255)        ),
    Label(  'broccoli'              , 51 ,   'food'             , 56      , (0, 68, 255)        ),
    Label(  'carrot'                , 52 ,   'food'             , 57      , (0, 51, 255)        ),
    Label(  'hot dog'               , 53 ,   'food'             , 58      , (0, 25, 255)        ),
    Label(  'pizza'                 , 54 ,   'food'             , 59      , (0, 8, 255)         ),
    Label(  'donut'                 , 55 ,   'food'             , 60      , (9, 0, 255)         ),
    Label(  'cake'                  , 56 ,   'food'             , 61      , (26, 0, 255)        ),
    Label(  'chair'                 , 57 ,   'furniture'        , 62      , (51, 0, 255)        ),
    Label(  'couch'                 , 58 ,   'furniture'        , 63      , (68, 0, 255)        ),
    Label(  'potted plant'          , 59 ,   'furniture'        , 64      , (85, 0, 255)        ),
    Label(  'bed'                   , 60 ,   'furniture'        , 65      , (102, 0, 255)       ),
    Label(  'dining table'          , 61 ,   'furniture'        , 67      , (128, 0, 255)       ),
    Label(  'toilet'                , 62 ,   'furniture'        , 70      , (145, 0, 255)       ),
    Label(  'tv'                    , 63 ,   'electronic'       , 72      , (162, 0, 255)       ),
    Label(  'laptop'                , 64 ,   'electronic'       , 73      , (179, 0, 255)       ),
    Label(  'mouse'                 , 65 ,   'electronic'       , 74      , (204, 0, 255)       ),
    Label(  'remote'                , 66 ,   'electronic'       , 75      , (221, 0, 255)       ),
    Label(  'keyboard'              , 67 ,   'electronic'       , 76      , (238, 0, 255)       ),
    Label(  'cell phone'            , 68 ,   'electronic'       , 77      , (255, 0, 255)       ),
    Label(  'microwave'             , 69 ,   'appliance'        , 78      , (255, 0, 229)       ),
    Label(  'oven'                  , 70 ,   'appliance'        , 79      , (255, 0, 212)       ),
    Label(  'toaster'               , 71 ,   'appliance'        , 80      , (255, 0, 195)       ),
    Label(  'sink'                  , 72 ,   'appliance'        , 81      , (255, 0, 178)       ),
    Label(  'refrigerator'          , 73 ,   'appliance'        , 82      , (255, 0, 153)       ),
    Label(  'book'                  , 74 ,   'indoor'           , 84      , (255, 0, 136)       ),
    Label(  'clock'                 , 75 ,   'indoor'           , 85      , (255, 0, 119)       ),
    Label(  'vase'                  , 76 ,   'indoor'           , 86      , (255, 0, 102)       ),
    Label(  'scissors'              , 77 ,   'indoor'           , 87      , (255, 0, 76)        ),
    Label(  'teddy bear'            , 78 ,   'indoor'           , 88      , (255, 0, 59)        ),
    Label(  'hair drier'            , 79 ,   'indoor'           , 89      , (255, 0, 42)        ),
    Label(  'toothbrush'            , 80 ,   'indoor'           , 90      , (255, 0, 25)        ),
]


#--------------------------------------------------------------------------------
# Create dictionaries for a fast lookup
#--------------------------------------------------------------------------------

# Please refer to the main method below for example usages!

# name to label object
name2label      = { label.name         : label for label in labels           }
# id to label object
id2label        = { label.id           : label for label in labels           }
# catId to label object
catIds2label    = { label.categoryId   : label.name for label in labels}
# all catIds
catIds          = [ label.categoryId for label in labels]
# all classes
classes         = [ label.name for label in labels if label.name != "unlabeled"]
# name to color
name2color      = { label.name         : label.color for label in labels}


