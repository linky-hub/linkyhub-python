# RegistrationsAttendanceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attended** | **bool** |  | 

## Example

```python
from linkyhub_api.models.registrations_attendance_request import RegistrationsAttendanceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationsAttendanceRequest from a JSON string
registrations_attendance_request_instance = RegistrationsAttendanceRequest.from_json(json)
# print the JSON string representation of the object
print(RegistrationsAttendanceRequest.to_json())

# convert the object into a dict
registrations_attendance_request_dict = registrations_attendance_request_instance.to_dict()
# create an instance of RegistrationsAttendanceRequest from a dict
registrations_attendance_request_from_dict = RegistrationsAttendanceRequest.from_dict(registrations_attendance_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


