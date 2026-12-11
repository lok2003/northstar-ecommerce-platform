{{- define "name" -}}
{{ .Chart.Name }}
{{- end -}}


{{- define "namespace" -}}
{{ .Values.namespace.name }}
{{- end }}