from collections import namedtuple

Label = namedtuple( 'Label' , ['name', 'id', 'color'])


labels = [
    #       name                      id     color
    Label(  'unlabeled'             ,  0 ,   (255, 255, 255)    ),
    Label(  'aeroplane'             ,  1 ,   (255, 0, 0)        ),
    Label(  'bicycle'               ,  2 ,   (255, 76, 0)       ),
    Label(  'bird'                  ,  3 ,   (255, 153, 0)      ),
    Label(  'boat'                  ,  4 ,   (255, 230, 0)      ),
    Label(  'bottle'                ,  5 ,   (204, 255, 0)      ),
    Label(  'bus'                   ,  6 ,   (127, 255, 0)      ),
    Label(  'car'                   ,  7 ,   (51, 255, 0)       ),
    Label(  'cat'                   ,  8 ,   (0, 255, 26)       ),
    Label(  'chair'                 ,  9 ,   (0, 255, 102)      ),
    Label(  'cow'                   , 10 ,   (0, 255, 179)      ),
    Label(  'diningtable'           , 11 ,   (0, 255, 255)      ),
    Label(  'dog'                   , 12 ,   (0, 178, 255)      ),
    Label(  'horse'                 , 13 ,   (0, 102, 255)      ),
    Label(  'motorbike'             , 14 ,   (0, 25, 255)       ),
    Label(  'person'                , 15 ,   (51, 0, 255)       ),
    Label(  'pottedplant'           , 16 ,   (128, 0, 255)      ),
    Label(  'sheep'                 , 17 ,   (204, 0, 255)      ),
    Label(  'sofa'                  , 18 ,   (255, 0, 229)      ),
    Label(  'train'                 , 19 ,   (255, 0, 153)      ),
    Label(  'tvmonitor'             , 20 ,   (255, 0, 76)       ),

]


#--------------------------------------------------------------------------------
# Create dictionaries for a fast lookup
#--------------------------------------------------------------------------------

# Please refer to the main method below for example usages!

# name to label object
name2label      = { label.name         : label for label in labels           }
# id to label object
id2label        = { label.id           : label for label in labels           }
# all classes
classes         = [ label.name for label in labels if label.name != "unlabeled"]
# name to color
name2color      = { label.name         : label.color for label in labels}
# ID to color
id2color        = { label.id           : label.color for label in labels}
