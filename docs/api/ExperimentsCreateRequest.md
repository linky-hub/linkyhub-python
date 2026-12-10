# ExperimentsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_id** | **str** | The block id. | 
**name** | **str** |  | 

## Example

```python
from linkyhub_api.models.experiments_create_request import ExperimentsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ExperimentsCreateRequest from a JSON string
experiments_create_request_instance = ExperimentsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(ExperimentsCreateRequest.to_json())

# convert the object into a dict
experiments_create_request_dict = experiments_create_request_instance.to_dict()
# create an instance of ExperimentsCreateRequest from a dict
experiments_create_request_from_dict = ExperimentsCreateRequest.from_dict(experiments_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


