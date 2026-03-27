import base64
import json
from openai import OpenAI

UPSTAGE_API_KEY="up_umcnF4X9TTC3KzXdUPNJuQobr8UaL"
FILE_PATH="./test_result/이상민_2.HEIC"
MIME_TYPE="application/HEIC"

client = OpenAI(
    base_url="https://api.upstage.ai/v1/information-extraction",
    api_key=UPSTAGE_API_KEY
)

# Read file
def encode_to_base64(file_path):
    with open(file_path, 'rb') as f:
        file_bytes = f.read()
        base64_encoded = base64.b64encode(file_bytes).decode('utf-8')
        return base64_encoded

base64_encoded = encode_to_base64(FILE_PATH)

# Information Extraction
extraction_response = client.chat.completions.create(
    model="information-extract",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:{MIME_TYPE};base64,{base64_encoded}"},
                },
            ],
        }
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "document_schema",
            "schema": {
                "type": "object",
                "properties": {
                    "question_6_amcl_particle_state": {
                        "type": "string",
                        "description": "Explanation of the meaning of AMCL particles spreading and gathering as seen in RViz, describing the stages according to the robot's movement."
                    },
                    "question_7_sensor_fusion_for_position_correction": {
                        "type": "string",
                        "description": "Explanation of which sensor combinations can be used to correct the robot's position through sensor fusion during autonomous driving in an outdoor parking lot, including the role of each sensor."
                    },
                    "question_8_turtlebot3_mapping_human_interference": {
                        "type": "string",
                        "description": "Answer regarding whether a map created by TurtleBot3 during mapping can be reused if a person passes by, and if there is a method to reuse it."
                    },
                    "question_9_criteria_for_good_map_and_mapping_methods": {
                        "type": "string",
                        "description": "Explanation of the criteria for a well-drawn map and methods that can be used during mapping to create a good map."
                    },
                    "question_10_turtlebot3_navigation_required_data": {
                        "type": "string",
                        "description": "Description of the data (topics, files, etc.) that must be prepared to run Navigation on TurtleBot3, focusing on the inputs required by the Navigation stack."
                    },
                    "question_11_minimum_requirements_for_autonomous_path_planning": {
                        "type": "string",
                        "description": "Explanation of the minimum information an autonomous driving robot must know to plan a path."
                    }
                }
            }
        }
    },
)

print(json.loads(extraction_response.choices[0].message.content))